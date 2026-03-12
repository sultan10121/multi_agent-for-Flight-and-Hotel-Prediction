from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)

def planner_agent(state):
    query = state.get("query", "")

    if not query:
        return {"plan": ""}

    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": f"Create a detailed travel plan for: {query}"}
        ]
    )

    plan_text = completion.choices[0].message.content
    print("\n[Planner Agent] Plan Generated:\n", plan_text)  # debug in CMD

    # Include the plan in state so response_agent can pass it to UI
    return {
        "plan": plan_text
    }