"""
Scrapy spider: collect PDF papers about "Deep Learning" from arXiv
and convert each one into a JSON record (metadata + full text).

Run:
    scrapy runspider dl_spider.py -O data/deep_learning_papers.json
Options (-a):
    -a query="deep learning"   search phrase
    -a limit=100               how many PDFs to keep
"""
import io
import os
import re
from urllib.parse import urlencode

import scrapy
from scrapy.exceptions import CloseSpider
from pypdf import PdfReader
import logging

# pypdf prints many harmless warnings about small PDF format errors: hide them
logging.getLogger("pypdf").setLevel(logging.ERROR)

ATOM = {"a": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom"}


def clean(text):
    """Collapse whitespace and join words split by line-break hyphens."""
    text = re.sub(r"-\n(\w)", r"\1", text or "")
    return re.sub(r"\s+", " ", text).strip()


class DeepLearningSpider(scrapy.Spider):
    name = "deep_learning_pdfs"
    allowed_domains = ["arxiv.org", "export.arxiv.org"]

    custom_settings = {
        # arXiv asks bots to wait ~3 s between requests: be polite.
        "DOWNLOAD_DELAY": 3,
        "CONCURRENT_REQUESTS": 1,
        "ROBOTSTXT_OBEY": False,   # export.arxiv.org API is meant for bots
        "USER_AGENT": "IR-course-student-project (scrapy)",
        "DOWNLOAD_TIMEOUT": 120,
        "RETRY_TIMES": 3,
        "LOG_LEVEL": "INFO",
        "FEED_EXPORT_ENCODING": "utf-8",
        "FEED_EXPORT_INDENT": 2,
    }

    def __init__(self, query="deep learning", limit=100, pdf_dir="pdfs", *a, **kw):
        super().__init__(*a, **kw)
        self.query = query
        self.limit = int(limit)
        self.pdf_dir = pdf_dir
        self.saved = 0
        os.makedirs(self.pdf_dir, exist_ok=True)

    # 1) Ask the arXiv API for paper metadata (ask for extra in case some PDFs fail)
    async def start(self):          # Scrapy >= 2.13 entry point
        params = {
            "search_query": f'all:"{self.query}"',
            "start": 0,
            "max_results": int(self.limit * 1.2) + 5,
            "sortBy": "relevance",
        }
        yield scrapy.Request("https://export.arxiv.org/api/query?" + urlencode(params),
                             callback=self.parse_search)

    # 2) Read each <entry> and follow its PDF link
    def parse_search(self, response):
        response.selector.register_namespace("a", ATOM["a"])
        response.selector.register_namespace("arxiv", ATOM["arxiv"])
        entries = response.xpath("//a:entry")
        self.logger.info("arXiv returned %d entries", len(entries))

        for e in entries:
            pdf_url = e.xpath("a:link[@title='pdf']/@href").get()
            if not pdf_url:
                continue
            meta = {
                "id": e.xpath("a:id/text()").get("").rsplit("/abs/", 1)[-1],
                "title": clean(e.xpath("a:title/text()").get()),
                "authors": e.xpath("a:author/a:name/text()").getall(),
                "published": e.xpath("a:published/text()").get(),
                "updated": e.xpath("a:updated/text()").get(),
                "categories": e.xpath("a:category/@term").getall(),
                "abstract": clean(e.xpath("a:summary/text()").get()),
                "abs_url": e.xpath("a:id/text()").get(),
                "pdf_url": pdf_url.replace("http://", "https://"),
            }
            yield scrapy.Request(meta["pdf_url"], callback=self.parse_pdf,
                                 cb_kwargs={"meta": meta})

    # 3) Download the PDF, save it, extract its text, emit a JSON record
    def parse_pdf(self, response, meta):
        if self.saved >= self.limit:
            raise CloseSpider("limit reached")
        if not response.body.startswith(b"%PDF"):
            self.logger.warning("Not a PDF: %s", response.url)
            return
        try:
            reader = PdfReader(io.BytesIO(response.body))
            pages = [clean(p.extract_text()) for p in reader.pages]
        except Exception as exc:
            self.logger.warning("Could not read %s: %s", response.url, exc)
            return

        full_text = "\n\n".join(pages)
        if len(full_text) < 500:          # skip scanned/empty PDFs
            self.logger.warning("Too little text in %s", response.url)
            return

        safe_id = re.sub(r"[^\w.-]", "_", meta["id"])
        pdf_path = os.path.join(self.pdf_dir, f"{safe_id}.pdf")
        with open(pdf_path, "wb") as f:
            f.write(response.body)

        self.saved += 1
        yield {
            "doc_id": self.saved,
            **meta,
            "pdf_path": pdf_path,
            "num_pages": len(pages),
            "num_words": len(full_text.split()),
            "text": full_text,
        }
