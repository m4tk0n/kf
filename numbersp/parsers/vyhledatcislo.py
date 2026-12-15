"""Parser for vyhledatcislo.cz."""
from .base import detail, links
LABEL_SELECTORS = ()  # Avoid interpreting page title/keywords as a rating.
def parse_detail(html): return detail(html, LABEL_SELECTORS)
def extract_links(html, page_url, num_re): return links(html, page_url, num_re)
