def portfolio_health(user_data):
    portfolio = user_data.get("portfolio", [])

    # ----------------------------
    # EMPTY PORTFOLIO (VERY IMPORTANT CASE)
    # ----------------------------
    if not portfolio:
        return {
            "message": "No portfolio found. You can start investing to build your portfolio.",
            "concentration_risk": {
                "top_position_pct": 0,
                "top_3_positions_pct": 0,
                "flag": "none"
            },
            "performance": {
                "note": "No portfolio yet"
            },
            "benchmark_comparison": {
                "note": "No investments to compare"
            },
            "observations": [
                {
                    "severity": "info",
                    "text": "You don't have investments yet. Start with a diversified ETF or index fund."
                }
            ],
            "disclaimer": "This is not investment advice. Investing involves risk."
        }

    # ----------------------------
    # TOTAL VALUE
    # ----------------------------
    total_value = sum([p["value"] for p in portfolio])

    # Sort descending
    sorted_portfolio = sorted(portfolio, key=lambda x: x["value"], reverse=True)

    # ----------------------------
    # CONCENTRATION
    # ----------------------------
    top_position_pct = (sorted_portfolio[0]["value"] / total_value) * 100

    top_3_value = sum([p["value"] for p in sorted_portfolio[:3]])
    top_3_positions_pct = (top_3_value / total_value) * 100

    # Flag logic
    if top_position_pct > 50:
        flag = "high"
    elif top_position_pct > 25:
        flag = "moderate"
    else:
        flag = "low"

    # ----------------------------
    # OBSERVATIONS
    # ----------------------------
    observations = []

    if top_position_pct > 50:
        observations.append({
            "severity": "warning",
            "text": f"{round(top_position_pct,1)}% of your portfolio is in one stock — high concentration risk."
        })
    elif top_position_pct > 25:
        observations.append({
            "severity": "info",
            "text": f"Your largest holding is {round(top_position_pct,1)}% — keep an eye on diversification."
        })

    if top_3_positions_pct > 80:
        observations.append({
            "severity": "warning",
            "text": f"Top 3 holdings make up {round(top_3_positions_pct,1)}% — consider spreading risk."
        })

    # Always helpful suggestion
    observations.append({
        "severity": "info",
        "text": "Diversifying across sectors and asset classes can reduce risk."
    })

    # ----------------------------
    # FINAL OUTPUT
    # ----------------------------
    return {
        "concentration_risk": {
            "top_position_pct": round(top_position_pct, 2),
            "top_3_positions_pct": round(top_3_positions_pct, 2),
            "flag": flag
        },
        "performance": {
            "note": "Performance tracking not implemented (market data needed)"
        },
        "benchmark_comparison": {
            "benchmark": "S&P 500",
            "note": "Benchmark comparison not implemented yet"
        },
        "observations": observations,
        "disclaimer": "This is not investment advice. Investing involves risk."
    }