from langgraph.graph import StateGraph, END

from agents.planner_agent import planner_agent
from agents.flight_agent import flight_agent
from agents.hotel_agent import hotel_agent
from agents.budget_agent import budget_agent
from agents.response_agent import response_agent

from graph.state import TravelState

builder = StateGraph(TravelState)

builder.add_node("planner", planner_agent)
builder.add_node("flight", flight_agent)
builder.add_node("hotel", hotel_agent)
builder.add_node("budget", budget_agent)
builder.add_node("response", response_agent)

builder.set_entry_point("planner")

builder.add_edge("planner", "flight")
builder.add_edge("flight", "hotel")
builder.add_edge("hotel", "budget")
builder.add_edge("budget", "response")
builder.add_edge("response", END)

graph = builder.compile()