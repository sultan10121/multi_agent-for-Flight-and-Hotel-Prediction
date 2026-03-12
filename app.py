import streamlit as st
from graph.workflow import graph  # Your backend AI planner

st.set_page_config(page_title="AI Travel Planner", layout="wide")

# --- Page selection ---
page = st.sidebar.selectbox("Navigate", ["Plan Trip", "About & Services"])

# --- CSS Styling ---
st.markdown("""
<style>
body {font-family:'Segoe UI', sans-serif; margin:0; padding:0;}
.header {background-color:#0d47a1; color:white; padding:20px 10px; display:flex; justify-content:space-between; align-items:center; border-radius:8px; margin-bottom:20px;}
.header h1 {margin:0; font-size:2rem;}
.nav-buttons button {margin-left:10px; padding:8px 16px; border:none; border-radius:6px; background-color:#1976d2; color:white; font-weight:bold; cursor:pointer; transition:0.3s;}
.nav-buttons button:hover {background-color:#1565c0;}
.hero {background-image:url('https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1600&q=80'); background-size:cover; background-position:center; border-radius:12px; padding:100px 20px; text-align:center; color:white;}
.hero h2 {font-size:3rem; margin-bottom:10px; text-shadow:2px 2px 6px rgba(0,0,0,0.5);}
.hero p {font-size:1.5rem; text-shadow:1px 1px 4px rgba(0,0,0,0.5);}
.section {padding:30px 20px; margin-bottom:30px;}
.section h3 {color:#0d47a1; font-size:2rem; margin-bottom:15px;}
.section p {color:#555; font-size:1rem; line-height:1.6;}
.trip-card {background-color:#ffffff; padding:20px; border-radius:12px; box-shadow:0 8px 20px rgba(0,0,0,0.15); margin-bottom:20px;}
.trip-card h4{color:#0d47a1; font-weight:bold; margin-top:0;}
.trip-card img{border-radius:8px; margin-bottom:10px; width:100%;}
.service-card {background-color:#ffffff; padding:15px; margin:10px; border-radius:10px; text-align:center; box-shadow:0 4px 12px rgba(0,0,0,0.1); transition:transform 0.2s;}
.service-card:hover{transform:scale(1.05);}
.service-card img{border-radius:8px; margin-bottom:10px; width:100%;}
.footer{background-color:#0d47a1; color:white; text-align:center; padding:20px; border-radius:8px;}
.footer a{color:white; text-decoration:none; font-weight:bold;}
.footer a:hover{text-decoration:underline;}
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="header">
    <h1>🌏 AI Travel Planner</h1>
    <div class="nav-buttons">
        <button>Home</button>
        <button>About</button>
        <button>Services</button>
        <button>Gallery</button>
        <button>Contact</button>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Page 1: Trip Planner ---
if page == "Plan Trip":
    # Hero
    st.markdown("""
    <div class="hero">
        <h2>Plan Your Trip</h2>
        <p>Get AI-powered personalized itineraries</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Trip planner form card
    st.markdown('<div class="section"><div class="trip-card">', unsafe_allow_html=True)
    query = st.text_area("Describe your trip", height=80)
    col1, col2 = st.columns(2)
    with col1:
        departure = st.text_input("Departure Airport Code", "NYC")
    with col2:
        arrival = st.text_input("Destination Airport Code", "LON")
    col3, col4 = st.columns(2)
    with col3:
        start = st.date_input("Start Date")
    with col4:
        end = st.date_input("End Date")
    plan_button = st.button("Plan Trip")
    st.markdown('</div></div>', unsafe_allow_html=True)
    
    if plan_button:
        days = (end - start).days
        if days <= 0:
            st.error("End date must be after start date")
        else:
            state = {
                "query": query,
                "departure": departure,
                "arrival": arrival,
                "start_date": str(start),
                "end_date": str(end),
                "days": days
            }
            # Call backend
            result = graph.invoke(state)
            flights = result.get("flights", [])
            hotels = result.get("hotels", [])
            plan_text = result.get("plan", "No detailed plan available")
            flight_price = result.get("flight_price_prediction", 0)
            hotel_price = result.get("hotel_price_prediction", 0)
            misc_cost = result.get("misc_cost", 0)
            total_cost = result.get("total_trip_cost", 0)
            
            # --- Flights ---
            st.markdown('<div class="trip-card"><h4>Flights</h4></div>', unsafe_allow_html=True)
            for f in flights:
                img_url = f.get("image_url", "https://images.unsplash.com/photo-1544986581-efac024faf62?auto=format&fit=crop&w=400&q=80")
                st.markdown(f'''
                <div class="trip-card">
                    <img src="{img_url}" width="400">
                    <h4>{f['airline']} {f['flight_number']}</h4>
                    <p>Departure: {f['departure']} | Arrival: {f['arrival']} | Duration: {f.get('duration','N/A')} | Price: ${f.get('price',0)}</p>
                </div>
                ''', unsafe_allow_html=True)
            
            # --- Hotels ---
            st.markdown('<div class="trip-card"><h4>Hotels</h4></div>', unsafe_allow_html=True)
            for h in hotels:
                img_url = h.get("image_url", "https://images.unsplash.com/photo-1501117716987-c8efb2c197b5?auto=format&fit=crop&w=400&q=80")
                st.markdown(f'''
                <div class="trip-card">
                    <img src="{img_url}" width="400">
                    <h4>{h['name']}</h4>
                    <p>Rating: {h.get('rating','N/A')} ⭐ | Price/Night: ${h.get('price_per_night',0)}</p>
                </div>
                ''', unsafe_allow_html=True)
            
            # --- Itinerary ---
            st.markdown('<div class="trip-card"><h4>Itinerary & Travel Plan</h4></div>', unsafe_allow_html=True)
            plan_lines = plan_text.split("\n")
            for line in plan_lines:
                if line.strip():
                    st.markdown(f'<div class="trip-card"><p>{line.strip()}</p></div>', unsafe_allow_html=True)
            
            # --- Costs ---
            st.markdown(f'''
            <div class="trip-card">
                <h4>Price Summary</h4>
                <p>Flight Price: ${flight_price}</p>
                <p>Hotel Price: ${hotel_price}</p>
                <p>Misc Cost: ${misc_cost}</p>
                <p><strong>Total Trip Cost: ${total_cost}</strong></p>
            </div>
            ''', unsafe_allow_html=True)

# --- Page 2: About, Services, Gallery ---
else:
    # About Section
    st.markdown('<div class="section"><h3>About Our Company</h3><p>Founded in 2020, AI Travel Planner provides personalized itineraries, hotel & flight recommendations, and budget optimization. Our mission is to simplify travel planning, offering seamless experiences worldwide.</p><p>We focus on comfort, affordability, and unique travel experiences, helping thousands plan memorable trips. Our AI agents analyze hundreds of options in seconds to save you time and money.</p></div>', unsafe_allow_html=True)
    
    # Services Section
    st.markdown('<div class="section"><h3>Our Services</h3><div style="display:flex; flex-wrap:wrap;">', unsafe_allow_html=True)
    services = [
        {"title":"Flight Booking","desc":"Best flights at competitive prices.","img":"https://images.unsplash.com/photo-1544986581-efac024faf62?auto=format&fit=crop&w=400&q=80"},
        {"title":"Hotel Booking","desc":"Hotels worldwide with reviews.","img":"https://images.unsplash.com/photo-1501117716987-c8efb2c197b5?auto=format&fit=crop&w=400&q=80"},
        {"title":"Itinerary Planning","desc":"AI-generated day-wise plans.","img":"https://images.unsplash.com/photo-1526772662000-3f88f10405ff?auto=format&fit=crop&w=400&q=80"},
        {"title":"Tour Packages","desc":"Customized packages for all.","img":"https://images.unsplash.com/photo-1519821172141-b0f84e27a5e6?auto=format&fit=crop&w=400&q=80"},
        {"title":"Visa Assistance","desc":"Help with documentation.","img":"https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=400&q=80"},
        {"title":"Travel Insurance","desc":"Peace of mind during travel.","img":"https://images.unsplash.com/photo-1557426279-55f3f40b98ff?auto=format&fit=crop&w=400&q=80"}
    ]
    for service in services:
        st.markdown(f'<div class="service-card"><img src="{service["img"]}" width="250"><h4>{service["title"]}</h4><p>{service["desc"]}</p></div>', unsafe_allow_html=True)
    st.markdown('</div></div>', unsafe_allow_html=True)
    
    # Gallery Section
    st.markdown('<div class="section"><h3>Travel Gallery</h3><div style="display:flex; flex-wrap:wrap;">', unsafe_allow_html=True)
    gallery_images = [
        "https://images.unsplash.com/photo-1544986581-efac024faf62?auto=format&fit=crop&w=400&q=80",
        "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=400&q=80",
        "https://images.unsplash.com/photo-1519821172141-b0f84e27a5e6?auto=format&fit=crop&w=400&q=80",
        "https://images.unsplash.com/photo-1526772662000-3f88f10405ff?auto=format&fit=crop&w=400&q=80",
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=400&q=80"
    ]
    for img in gallery_images:
        st.markdown(f'<img src="{img}" width="300" style="margin:10px; border-radius:8px;">', unsafe_allow_html=True)
    st.markdown('</div></div>', unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
<div class="footer">
    © 2026 AI Travel Planner | Contact: info@example.com | <a href="#">Privacy Policy</a>
</div>
""", unsafe_allow_html=True)