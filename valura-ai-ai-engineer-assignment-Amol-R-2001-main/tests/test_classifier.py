from src.classifier import classify


def test_portfolio_query():
    result = classify("how is my portfolio")

    assert result["agent"] == "portfolio_health"
    assert result["intent"] == "portfolio_analysis"


def test_compare_query():
    result = classify("compare AAPL vs TSLA")

    assert result["agent"] == "market_research"
    assert "AAPL" in result["entities"]["tickers"]
    assert "TSLA" in result["entities"]["tickers"]


def test_calculator_query():
    result = classify("calculate returns on 10000")

    assert result["agent"] == "financial_calculator"
    assert result["intent"] == "financial_calculation"


def test_unknown_query():
    result = classify("tell me a joke")

    assert result["agent"] == "not_implemented"