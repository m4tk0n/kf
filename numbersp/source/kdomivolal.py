"""kdomivolal.eu - komunitní seznam (při HTTP 403 se interval automaticky natahuje)."""
from base import ListingSource


class Source(ListingSource):
    name = "kdomivolal"
