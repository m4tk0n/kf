"""Parser for kdomivolal.eu."""
from .base import detail, links
LABEL_SELECTORS = ()  # No verified rating selector yet; unknown is intentional.
def parse_detail(html): return detail(html, LABEL_SELECTORS)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
