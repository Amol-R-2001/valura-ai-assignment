from src.agents.portfolio_health import portfolio_health


def test_empty_portfolio():
    result = portfolio_health({"portfolio": []})
    assert "message" in result


def test_concentration():
    data = {
        "portfolio": [
            {"ticker": "AAPL", "value": 9000},
            {"ticker": "MSFT", "value": 1000}
        ]
    }

    result = portfolio_health(data)

    assert result["concentration_risk"]["flag"] == "high"