from src.agents.portfolio_health import portfolio_health


def test_portfolio_basic():
    user_data = {
        "portfolio": [
            {"ticker": "AAPL", "value": 5000},
            {"ticker": "TSLA", "value": 3000},
            {"ticker": "MSFT", "value": 2000},
        ]
    }

    result = portfolio_health(user_data)

    assert "concentration_risk" in result
    assert "observations" in result
    assert result["concentration_risk"]["top_position_pct"] > 0


def test_empty_portfolio():
    user_data = {"portfolio": []}

    result = portfolio_health(user_data)

    assert result["concentration_risk"]["flag"] == "none"