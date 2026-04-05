# Sales Effectiveness & Profitability Analysis

This project analyzes retail transaction performance for **November 2025 to December 2025** using SQL and Python. It evaluates sales, profit, margin, discount impact, and segment-level profitability, then packages the findings into an executive dashboard.

## Project Deliverables
- Reproducible retail transaction dataset
- SQL-ready SQLite database and analysis queries
- Python analysis with hypothesis testing
- Executive summary and dashboard

## Folder Structure
- `data/`: generated CSV dataset and SQLite database
- `sql/`: schema and business analysis queries
- `scripts/`: dataset generation and analytics pipeline
- `assets/`: exported charts
- `reports/`: executive dashboard, summary, and SQL output snapshot

## How to Run
```bash
cd /Users/ravikoundilya/Downloads/retail_sales_effectiveness_project
python3 scripts/generate_dataset.py
python3 scripts/analyze_retail.py
```

## Business Questions Answered
- Which regions and categories drive the highest sales and profit?
- How do discounts affect profit margin performance?
- Are there statistically significant profitability differences across customer segments?
- What actions would improve sales effectiveness without sacrificing margin?

## Statistical Tests
- Welch's t-test comparing low-discount and high-discount order profit margins
- One-way ANOVA to test whether average profit margins differ across customer segments

## Resume-Ready Project Description
Performed SQL and Python-based analysis on retail transaction data to evaluate sales, profit, and margin performance across regions and product categories. Applied hypothesis testing to assess discount impact and segment-level profitability differences. Translated analytical findings into data-backed recommendations and summarized key insights through an executive dashboard.
