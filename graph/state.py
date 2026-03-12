from typing import TypedDict, List, Dict

class TravelState(TypedDict, total=False):

    query: str
    departure: str
    arrival: str
    start_date: str
    end_date: str
    days: int

    plan: str

    flights: List[Dict]
    hotels: List[Dict]

    flight_price_prediction: float
    hotel_price_prediction: float

    misc_cost: float
    total_trip_cost: float