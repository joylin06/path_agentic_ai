
import os
from serpapi import GoogleSearch

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

def search_hotels(
    location: str,
    check_in_date: str,
    check_out_date: str,
    adults: int = 1,
    max_results: int = 5,
    sort_by_price: bool = True,
):
    """
    Query SerpAPI Google Hotels API and return a list of hotel options.

    Args:
        location: Location name for hotel search (e.g., "Cambridge, MA")
        check_in_date: "YYYY-MM-DD"
        check_out_date: "YYYY-MM-DD"
        adults: number of adults
        max_results: limit of returned hotel entries
        sort_by_price: whether to sort by lowest price first

    Returns:
        List of hotel dicts: {name, address, price_per_night, rating, link}
    """
    if SERPAPI_API_KEY is None:
        raise ValueError("SERPAPI_API_KEY environment variable not set")

    params = {
        "engine": "google_hotels",
        "api_key": SERPAPI_API_KEY,
        "q": f"Hotels in {location}",
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "adults": adults,
        "currency": "USD",
        "gl": "us",     # country context
        "hl": "en",     # language
    }

    # Optional: sort by lowest price
    if sort_by_price:
        params["sort_by"] = "3" 

    search = GoogleSearch(params)
    results = search.get_dict()

    # Check search status
    status = results.get("search_metadata", {}).get("status")
    if status != "Success":
        print("Hotel search API status:", status)
        return []

    properties = results.get("properties", [])
    hotels_list = []

    for hotel in properties[:max_results]:
        hotels_list.append({
            "name": hotel.get("name"),
            "price_per_night": (
                hotel.get("rate_per_night", {}).get("lowest")
                if hotel.get("rate_per_night") else None
            ),
            "nearby_places": hotel.get("nearby_places"),
            "rating": hotel.get("overall_rating"),
            "link": hotel.get("link"),
        })

    return hotels_list

