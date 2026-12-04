from dataclasses import dataclass

@dataclass
class Listing:
    listing_id: str
    city: str
    beds: int
    baths: float
    sqft: int
    price: float
    sold: bool = False
