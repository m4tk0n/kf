"""Parser for kdovolal.hledam.info."""
from .base import detail, links
LABEL_SELECTORS = ()
def parse_detail(html, hint=None): return detail(html, LABEL_SELECTORS, hint)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
