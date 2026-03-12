import requests
from config import AMADEUS_API_KEY, AMADEUS_SECRET
import random  # <-- added for dummy price prediction

def get_amadeus_token():
    """Fetch OAuth token from Amadeus API"""
    try:
        url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        payload = {
            "grant_type": "client_credentials",
            "client_id": AMADEUS_API_KEY,
            "client_secret": AMADEUS_SECRET
        }
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        resp = requests.post(url, data=payload, headers=headers)
        resp.raise_for_status()
        return resp.json().get("access_token")
    except Exception as e:
        print("Error fetching Amadeus token:", e)
        return None

def get_hotels(city_code):
    """
    Fetch hotels by city code using Amadeus API.
    Returns fallback hotels if API fails or token is missing.
    """
    token = get_amadeus_token()
    if not token:
        print("No token available, using fallback hotels")
        return [
            {"name": "Test Hotel A", "rating": 4.5, "price_per_night": 120},
            {"name": "Test Hotel B", "rating": 4.0, "price_per_night": 100},
            {"name": "Demo Hotel C", "rating": 3.5, "price_per_night": 80}
        ]

    try:
        url = f"https://test.api.amadeus.com/v2/shopping/hotel-offers?cityCode={city_code}&radius=5&radiusUnit=KM&view=FULL"
        headers = {"Authorization": f"Bearer {token}"}
        resp = requests.get(url, headers=headers)
        resp.raise_for_status()
        data = resp.json()

        hotels = []
        for offer in data.get("data", []):
            hotel_info = offer.get("hotel", {})
            hotels.append({
                "name": hotel_info.get("name", "Unknown Hotel"),
                "rating": hotel_info.get("rating", 0),
                "price_per_night": float(offer.get("offers", [{}])[0].get("price", {}).get("base", 0))
            })

        if not hotels:
            # fallback if API returns empty list
            hotels = [
                {"name": "Test Hotel A", "rating": 4.5, "price_per_night": 120},
                {"name": "Test Hotel B", "rating": 4.0, "price_per_night": 100},
                {"name": "Demo Hotel C", "rating": 3.5, "price_per_night": 80}
            ]

        return hotels

    except Exception as e:
        print("Hotel API error:", e)
        # fallback
        return [
            {"name": "Test Hotel A", "rating": 4.5, "price_per_night": 120},
            {"name": "Test Hotel B", "rating": 4.0, "price_per_night": 100},
            {"name": "Demo Hotel C", "rating": 3.5, "price_per_night": 80}
        ]

# ----- NEW FUNCTION ADDED -----
def predict_hotel_price(stay_days: int):
    """
    Dummy function to predict hotel price based on number of stay days.
    """
    base_price_per_day = 100
    # Simple calculation: price increases with days
    price = base_price_per_day * stay_days
    # Add some random variation to simulate different hotels
    price += random.randint(0, 50)
    return round(price, 2)
