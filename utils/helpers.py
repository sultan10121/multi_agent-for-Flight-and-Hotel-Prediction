def sort_hotels_by_rating(hotels):

    return sorted(hotels, key=lambda x: x.get("rating",0), reverse=True)


def format_hotels(hotels):

    formatted = []

    for h in hotels:
        formatted.append({
            "name": h.get("name","Unknown"),
            "rating": h.get("rating",0),
            "price_per_night": h.get("price_per_night",0)
        })

    return formatted


def format_flights(flights):

    formatted = []

    for f in flights:

        formatted.append({
            "airline": f.get("airline","Unknown"),
            "flight_number": f.get("flight_number","N/A"),
            "departure": f.get("departure","Unknown"),
            "arrival": f.get("arrival","Unknown")
        })

    return formatted