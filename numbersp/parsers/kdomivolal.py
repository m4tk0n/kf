"""Parser for kdomivolal.eu."""
from .base import detail, links
LABEL_SELECTORS = ()  # No verified rating selector yet; unknown is intentional.
def parse_detail(html, hint=None): return detail(html, LABEL_SELECTORS, hint)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
