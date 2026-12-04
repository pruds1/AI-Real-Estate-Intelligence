from realty.listings import Listing

def select_comps(subject: Listing, inventory: list, limit: int = 3) -> list:
    same_city = [item for item in inventory if item.sold and item.city == subject.city and item.listing_id != subject.listing_id]
    same_city.sort(key=lambda item: abs(item.sqft - subject.sqft))
    return same_city[:limit]
