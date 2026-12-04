def city_snapshot(inventory, city: str) -> dict:
    sold = [item for item in inventory if item.sold and item.city == city and item.sqft]
    if not sold:
        return {"city": city, "sold_count": 0, "median_price": None, "median_price_per_foot": None}
    prices = sorted(item.price for item in sold)
    per_foot = sorted(item.price / item.sqft for item in sold)
    mid = len(prices) // 2
    return {
        "city": city,
        "sold_count": len(sold),
        "median_price": prices[mid],
        "median_price_per_foot": round(per_foot[mid], 2),
    }
