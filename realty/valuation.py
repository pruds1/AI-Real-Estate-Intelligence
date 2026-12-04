from realty.comps import select_comps
from realty.listings import Listing

def estimate(subject: Listing, inventory: list) -> dict:
    comps = select_comps(subject, inventory)
    if not comps:
        return {"listing_id": subject.listing_id, "estimate": None, "comps": []}
    price_per_foot = sum(item.price / item.sqft for item in comps) / len(comps)
    bed_delta = subject.beds - sum(item.beds for item in comps) / len(comps)
    adjusted = price_per_foot * subject.sqft + bed_delta * 8000
    return {
        "listing_id": subject.listing_id,
        "estimate": round(adjusted, 2),
        "comps": [item.listing_id for item in comps],
        "price_per_foot": round(price_per_foot, 2),
    }
