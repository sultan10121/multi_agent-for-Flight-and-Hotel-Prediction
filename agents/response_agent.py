def response_agent(state):
    """
    Prepares all the data to show in UI, including plan text
    """
    return {
        "flights": state.get("flights", []),
        "hotels": state.get("hotels", []),
        "flight_price_prediction": state.get("flight_price_prediction", 0),
        "hotel_price_prediction": state.get("hotel_price_prediction", 0),
        "misc_cost": state.get("misc_cost", 0),
        "total_trip_cost": state.get("total_trip_cost", 0),
        "plan_text": state.get("plan", "")  # Add Groq plan to UI
    }