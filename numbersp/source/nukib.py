"""NÚKIB – oficiální RSS/Atom upozornění."""
from source.rss_police import Source as FeedSource


class Source(FeedSource):
    name = "nukib"
