from src.classifier import classify
from src.agents.portfolio_health import portfolio_health


def route(query: str):
    classification = classify(query)

    agent = classification.get("agent")

    # Dummy user data (for now)
    user_data = {
        "portfolio": [
            {"ticker": "AAPL", "value": 5000},
            {"ticker": "MSFT", "value": 5000}
        ]
    }

    # -------------------------
    # ROUTING
    # -------------------------
    if agent == "portfolio_health":
        result = portfolio_health(user_data)

        return {
            "agent": agent,
            "result": result,
            "metadata": classification
        }

    # -------------------------
    # STUB AGENTS
    # -------------------------
    return {
        "agent": "not_implemented",
        "message": "This agent is not implemented yet.",
        "metadata": classification
    }