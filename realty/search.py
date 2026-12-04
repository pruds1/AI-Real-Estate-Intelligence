def filter_listings(inventory, city=None, min_beds=None, max_price=None, sold=None):
    rows = inventory
    if city is not None:
        rows = [item for item in rows if item.city == city]
    if min_beds is not None:
        rows = [item for item in rows if item.beds >= min_beds]
    if max_price is not None:
        rows = [item for item in rows if item.price <= max_price]
    if sold is not None:
        rows = [item for item in rows if item.sold is sold]
    return rows
