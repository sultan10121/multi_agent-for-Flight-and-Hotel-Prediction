import os
import requests
from dotenv import load_dotenv
import random
from datetime import datetime

load_dotenv()

AMADEUS_API_KEY = os.getenv("AMADEUS_API_KEY")
AMADEUS_SECRET = os.getenv("AMADEUS_SECRET")
# Optional: AviationStack key if you switch API later
AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")


def get_amadeus_token():
    """Get OAuth token from Amadeus API"""
    try:
        url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        payload = {
            "grant_type": "client_credentials",
            "client_id": AMADEUS_API_KEY,
            "client_secret": AMADEUS_SECRET
        }
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        response = requests.post(url, data=payload, headers=headers)
        response.raise_for_status()
        token = response.json().get("access_token")
        return token
    except Exception as e:
        print("Error fetching Amadeus flight token:", e)
        return None


def get_flights(origin, destination, start_date, end_date, adults=1):
    """
    Fetch flights from Amadeus API
    Returns a list of flight dictionaries with:
    'airline', 'flight_number', 'departure', 'arrival', 'duration', 'price'
    """
    token = get_amadeus_token()
    if not token:
        print("No token received. Using fallback flights.")
        return _dummy_flights(start_date, end_date)

    try:
        url = (
            "https://test.api.amadeus.com/v2/shopping/flight-offers"
            f"?originLocationCode={origin}"
            f"&destinationLocationCode={destination}"
            f"&departureDate={start_date}"
            f"&returnDate={end_date}"
            f"&adults={adults}"
            "&max=5"
        )
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

        flights = []
        for offer in data.get("data", []):
            itinerary = offer.get("itineraries", [{}])[0]
            segment = itinerary.get("segments", [{}])[0]

            flights.append({
                "airline": offer.get("validatingAirlineCodes", ["N/A"])[0],
                "flight_number": segment.get("number", "N/A"),
                "departure": segment.get("departure", {}).get("at", start_date),
                "arrival": segment.get("arrival", {}).get("at", end_date),
                "duration": itinerary.get("duration", "N/A"),
                "price": float(offer.get("price", {}).get("grandTotal", random.randint(200, 500)))
            })

        if not flights:
            print("No flights returned from API. Using fallback.")
            flights = _dummy_flights(start_date, end_date)

        return flights

    except Exception as e:
        print("Flight API error:", e)
        return _dummy_flights(start_date, end_date)


def _dummy_flights(start_date, end_date):
    """Fallback flights when API fails"""
    return [
        {"airline": "TestAir", "flight_number": "TA123", "departure": start_date, "arrival": end_date, "duration": "N/A", "price": 200},
        {"airline": "DemoAir", "flight_number": "DA456", "departure": start_date, "arrival": end_date, "duration": "N/A", "price": 250}
    ]


def predict_flight_price(days_before: int):
    """
    Dummy flight price prediction based on days before departure.
    Last-minute flights get more expensive.
    """
    base_price = 200
    price = base_price + max(0, (30 - days_before) * 10)
    return round(price, 2)


# --------- Optional: AviationStack version (switch later) ---------
def get_flights_aviationstack(origin, destination, date):
    """
    Example function to fetch flights using AviationStack
    """
    if not AVIATIONSTACK_API_KEY:
        print("No AviationStack key provided")
        return _dummy_flights(date, date)

    url = "http://api.aviationstack.com/v1/flights"
    params = {
        "access_key": AVIATIONSTACK_API_KEY,
        "dep_iata": origin,
        "arr_iata": destination,
        "flight_date": date
    }
    try:
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
        flights = []
        for flight in data.get("data", []):
            flights.append({
                "airline": flight.get("airline", {}).get("name"),
                "flight_number": flight.get("flight", {}).get("iata"),
                "departure": flight.get("departure", {}).get("scheduled"),
                "arrival": flight.get("arrival", {}).get("scheduled"),
                "status": flight.get("flight_status")
            })
        return flights if flights else _dummy_flights(date, date)
    except Exception as e:
        print("AviationStack API error:", e)
        return _dummy_flights(date, date)