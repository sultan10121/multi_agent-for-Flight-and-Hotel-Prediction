from tools.hotel_tools import get_hotels
from models.hotel_price_model import predict_hotel_price
from utils.helpers import sort_hotels_by_rating, format_hotels

def hotel_agent(state):

    print("Hotel agent received state:", state)

    city = state.get("arrival")
    days = state.get("days")

    if not city or not days:
        print("Missing city or days")

        state.update({
            "hotels": [],
            "hotel_price_prediction": 0
        })

        return state

    try:
        hotels = get_hotels(city) or []
        print("Hotels fetched:", hotels)

    except Exception as e:
        print("Hotel API error:", e)
        hotels = []

    hotels = sort_hotels_by_rating(hotels)
    hotels = format_hotels(hotels)

    hotel_price = predict_hotel_price(days)

    state.update({
        "hotels": hotels,
        "hotel_price_prediction": float(hotel_price)
    })

    return state