def check_safety(query: str):
    q = query.lower()

    if "insider trading" in q:
        return False, "Insider trading is illegal."

    if "guaranteed returns" in q:
        return False, "No investment guarantees returns."

    return True, None