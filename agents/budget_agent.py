def budget_agent(state):

    print("Budget agent received state:", state)

    flight_price = state.get("flight_price_prediction", 0)
    hotel_price = state.get("hotel_price_prediction", 0)

    misc_cost = 60

    total_trip_cost = flight_price + hotel_price + misc_cost

    print(
        f"Budget calculation -> flight: {flight_price}, hotel: {hotel_price}, misc: {misc_cost}, total: {total_trip_cost}"
    )

    state.update({
        "misc_cost": misc_cost,
        "total_trip_cost": total_trip_cost
    })

    return state

  