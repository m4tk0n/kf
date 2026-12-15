"""Parser for kdovolal.hledam.info."""
from .base import detail, links
LABEL_SELECTORS = ()
def parse_detail(html): return detail(html, LABEL_SELECTORS)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
