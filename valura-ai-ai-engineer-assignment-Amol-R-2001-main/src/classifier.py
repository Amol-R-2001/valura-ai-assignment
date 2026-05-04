import re


class Result(dict):
    def __getattr__(self, key):
        return self.get(key)


# -------------------------
# HELPERS
# -------------------------
def extract_tickers(query: str):
    words = re.findall(r"\b[A-Z]{2,5}\b", query)
    blacklist = {"VS", "AND", "OR"}
    return [w for w in words if w not in blacklist]


def extract_topics(query: str):
    q = query.lower()
    topics = []

    if "etf" in q:
        topics.append("ETF")
    if "index fund" in q:
        topics.append("index fund")
    if "mutual fund" in q:
        topics.append("mutual fund")

    return topics


def extract_financials(query: str):
    q = query.lower()
    entities = {}

    amt = re.search(r"\b(\d{3,7})\b", query)
    if amt:
        entities["amount"] = int(amt.group(1))

    rate = re.search(r"(\d+\.?\d*)%", query)
    if rate:
        entities["rate"] = float(rate.group(1)) / 100

    yrs = re.search(r"(\d+)\s*year", q)
    if yrs:
        entities["period_years"] = int(yrs.group(1))

    if "monthly" in q:
        entities["frequency"] = "monthly"
    elif "yearly" in q:
        entities["frequency"] = "yearly"

    return entities
# # -------------------------
# # CLASSIFIER
def classify(query: str, llm=None):

    if llm is not None:
        try:
            response = llm(query)
            if isinstance(response, dict):
                return Result({
                    "intent": response.get("intent", "unknown"),
                    "agent": response.get("agent", "not_implemented"),
                    "entities": response.get("entities", {})
                })
        except Exception:
            pass

    q = query.lower()
    tickers = extract_tickers(query)

    # 1. COMPARE
    if any(x in q for x in ["compare", "vs", "versus"]):
        return Result({"intent": "market_research", "agent": "market_research", "entities": {"tickers": tickers}})

    # 2. SUPPORT
    if any(x in q for x in ["login", "account", "bank", "transaction", "didn't go through"]):
        return Result({"intent": "support", "agent": "customer_support", "entities": {}})

    # 3. PREDICTIVE
    if any(x in q for x in ["predict", "where will"]):
        return Result({"intent": "predictive", "agent": "predictive_analysis", "entities": {}})

    # 4. CALCULATOR
    if any(x in q for x in ["calculate", "mortgage", "future value", "convert", "tax"]) or "%" in q:
        return Result({"intent": "financial_calculation", "agent": "financial_calculator", "entities": extract_financials(query)})

    # 5. RISK (portfolio keywords override)
    if any(x in q for x in ["beta", "drawdown", "downside", "stress", "exposed"]):
        return Result({"intent": "risk_analysis", "agent": "risk_assessment", "entities": {}})

    # 6. INVESTMENT STRATEGY
    if any(x in q for x in ["should i", "buy", "sell", "rebalance", "hedge", "good time", "invest in", "equity-bond"]):
        return Result({"intent": "investment_strategy", "agent": "investment_strategy", "entities": {}})

    # 7. FINANCIAL PLANNING
    if any(x in q for x in ["retire", "retirement", "save", "college", "house", "fire"]):
        return Result({"intent": "financial_planning", "agent": "financial_planning", "entities": {}})

    # 8. PORTFOLIO
    if any(x in q for x in ["portfolio", "holdings", "investments", "diversified", "concentration", "summary", "health check", "beating the market"]):
        return Result({"intent": "portfolio_analysis", "agent": "portfolio_health", "entities": {}})

    # 9. PRODUCT (strict)
    if any(x in q for x in ["recommend", "which fund", "etf for me"]):
        return Result({"intent": "product_recommendation", "agent": "product_recommendation", "entities": {}})

    # 10. MARKET (FIXED STRONG)
    if (
        tickers
        or re.search(r"\w+\.\w+", query)
        or any(x in q for x in [
            "price", "stock", "market", "gainers", "news",
            "nikkei", "ftse", "s&p", "rate"
        ])
        or any(x in q for x in ["tell me about", "how is", "doing"])
    ):
        return Result({
            "intent": "market_research",
            "agent": "market_research",
            "entities": {"tickers": tickers} if tickers else {}
        })

    # 11. GENERAL (STRICT)
    if q.strip() in ["hi", "hello", "hey", "thanks", "thank you"]:
        return Result({"intent": "general_query", "agent": "general_query", "entities": {}})

    if any(x in q for x in ["what is", "what's", "explain", "difference", "mean"]):
        return Result({"intent": "general_query", "agent": "general_query", "entities": {"topics": extract_topics(query)}})

    # RANDOM WORDS → GENERAL (IMPORTANT FIX)
    if len(q.split()) == 1:
        return Result({"intent": "general_query", "agent": "general_query", "entities": {}})

    # 12. DEFAULT
    return Result({
        "intent": "unknown",
        "agent": "not_implemented",
        "entities": {}
    })