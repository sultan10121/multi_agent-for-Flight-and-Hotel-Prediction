from tools.flight_tools import get_flights
from models.flight_price_model import predict_flight_price
from utils.helpers import format_flights

def flight_agent(state):

    departure = state.get("departure")
    arrival = state.get("arrival")
    start_date = state.get("start_date")
    end_date = state.get("end_date")

    print("flight_agent received state:", state)

    missing_fields = []
    if not departure:
        missing_fields.append("departure")
    if not arrival:
        missing_fields.append("arrival")
    if not start_date:
        missing_fields.append("start_date")
    if not end_date:
        missing_fields.append("end_date")

    if missing_fields:
        print(f"Missing required input(s): {', '.join(missing_fields)}")

        state.update({
            "flights": [],
            "flight_price_prediction": 0
        })

        return state

    flights = get_flights(departure, arrival, start_date, end_date) or []
    print("Flights fetched:", flights)

    flights = format_flights(flights)

    flight_price = predict_flight_price(20)

    state.update({
        "flights": flights,
        "flight_price_prediction": float(flight_price)
    })

    return state