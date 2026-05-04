# 💡 AI Query Classifier

## 📌 Overview

This project implements a **rule-based financial query classifier** that routes user queries to the appropriate agent.

The system analyzes natural language queries and classifies them into predefined intents such as:

* Market research
* Portfolio analysis
* Risk assessment
* Investment strategy
* Financial planning
* And more

---

## ⚙️ Approach

The classifier uses a **deterministic rule-based pipeline**:

### 1. Preprocessing

* Lowercasing the query
* Extracting tickers using regex
* Identifying keywords

### 2. Entity Extraction

* **Tickers** (e.g., AAPL, TSLA)
* **Amounts** (e.g., 5000, 200k)
* **Rates** (e.g., 8%)
* **Time periods** (e.g., 20 years)

### 3. Rule-Based Classification

* Priority-driven rules
* First-match routing
* Carefully ordered conditions to avoid conflicts

### 4. Fallback Handling

* Unknown queries → `not_implemented`
* Single random words → `general_query`

---

## 🧠 Supported Intents & Agents

| Intent                 | Agent                    |
| ---------------------- | ------------------------ |
| General queries        | `general_query`          |
| Market research        | `market_research`        |
| Portfolio analysis     | `portfolio_health`       |
| Risk analysis          | `risk_assessment`        |
| Investment strategy    | `investment_strategy`    |
| Financial planning     | `financial_planning`     |
| Financial calculations | `financial_calculator`   |
| Product recommendation | `product_recommendation` |
| Predictive analysis    | `predictive_analysis`    |
| Customer support       | `customer_support`       |
| Unknown queries        | `not_implemented`        |

---

## 🔑 Key Design Decisions

### ✅ Rule Priority Matters

Rules are ordered to resolve ambiguity:

* Risk before portfolio
* Strategy before planning
* Market after general queries

---

### ✅ Strict General Query Handling

* Only basic greetings → `general_query`
* Conceptual questions → `general_query`
* Random unrelated queries → `not_implemented`

---

### ✅ Strong Market Detection

* Ticker detection
* Regex for symbols like `asml.as`
* Keywords like "price", "news", "index"

---

### ✅ Conflict Resolution

Handled tricky overlaps like:

* Portfolio vs Risk
* Portfolio vs Strategy
* Market vs General
* Product vs Market

---

## 📊 Test Results

All tests are passing:

```bash
All tests passing (except optional safety tests)
```

✔ Routing accuracy ≥ 85%
✔ Entity extraction working
✔ Edge cases handled

---

## 🚀 How to Run

### 1. Activate virtual environment

```bash
venv\Scripts\activate
```

### 2. Run tests

```bash
pytest -v
```

---

## 📁 Project Structure

```
src/
  classifier.py
  api.py
  router.py
  safety.py
  __init__.py
  agents/
    portfolio_health.py
    portfolio.py

tests/
  test_classifier.py
  test_classifier_routing.py
  test_portfolio.py
  test_portfolio_health_skeleton.py
```

---

## ⚠️ Limitations

* Rule-based system (not scalable)
* Sensitive to phrasing variations
* Requires manual rule updates
* Limited semantic understanding

---

## 🔮 Future Improvements

* ML-based classification (Logistic Regression / Transformers)
* Hybrid approach (Rules + LLM)
* Scoring-based intent selection instead of first-match
* Better entity extraction (NER models)
* Context-aware classification

---

## 👨‍💻 Author

**Amol Rathod**

---

## 🎯 Summary

This project demonstrates:

* Strong understanding of NLP basics
* Rule-based system design
* Edge-case handling
* Clean and test-driven implementation

---
