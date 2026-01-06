from serpapi import GoogleSearch
import os

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

def search_flights(
    departure_id: str,
    arrival_id: str,
    outbound_date: str,
    return_date: str,
    max_results: int = 3,
    deep_search: bool = False,
):
    """
    Query SerpAPI Google Flights and return a list of flight options.
    """

    params = {
        "engine": "google_flights",
        "api_key": SERPAPI_API_KEY,
        "departure_id": departure_id,
        "arrival_id": arrival_id,
        "outbound_date": outbound_date,
        "return_date": return_date,
        "gl": "us", 
        "hl": "en",
        "currency": "USD",
        "deep_search": deep_search,
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    # Check if API search was successful
    status = results.get("search_metadata", {}).get("status")
    if status != "Success":
        print("Flight search API did not return success:", status)
        return []

    # Combine best_flights + other_flights if available
    flight_blocks = []
    if "best_flights" in results:
        flight_blocks += results["best_flights"]
    if "other_flights" in results:
        flight_blocks += results["other_flights"]

    flights_list = []

    for flight_block in flight_blocks[:max_results]:
        # Each block may contain multiple legs
        legs = flight_block.get("flights", [])

        if not legs:
            continue

        # Build a simple summary object
        first_leg = legs[0]
        last_leg = legs[-1]

        flights_list.append(
            {
                "airline": first_leg.get("airline"),
                "departure_airport": first_leg.get("departure_airport", {}).get("id"),
                "departure_time": first_leg.get("departure_airport", {}).get("time"),
                "arrival_airport": last_leg.get("arrival_airport", {}).get("id"),
                "arrival_time": last_leg.get("arrival_airport", {}).get("time"),
                "duration": flight_block.get("duration"),
                "price": flight_block.get("price"),
            }
        )

    return flights_list
