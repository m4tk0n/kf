"""Parser for kdo-volal.eu."""
from .base import detail, links
LABEL_SELECTORS = ()  # Site-specific selectors require verified HTML fixtures.
def parse_detail(html, hint=None): return detail(html, LABEL_SELECTORS, hint)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
