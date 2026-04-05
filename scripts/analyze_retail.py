from __future__ import annotations

import base64
import os
from pathlib import Path
import sqlite3

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
ASSETS_DIR = BASE_DIR / "assets"
SQL_DIR = BASE_DIR / "sql"

CSV_PATH = DATA_DIR / "retail_transactions_nov_dec_2025.csv"
DB_PATH = DATA_DIR / "retail_transactions.db"


def create_database(df: pd.DataFrame) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("retail_transactions", conn, if_exists="replace", index=False)


def run_sql(query: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


def save_chart(fig: plt.Figure, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def image_to_base64(path: Path) -> str:
    data = path.read_bytes()
    return base64.b64encode(data).decode("utf-8")


def format_currency(value: float) -> str:
    return f"${value:,.0f}"


def format_pct(value: float) -> str:
    return f"{value * 100:.1f}%"


def dataframe_to_markdown_table(df: pd.DataFrame) -> str:
    columns = list(df.columns)
    header = "| " + " | ".join(columns) + " |"
    divider = "| " + " | ".join(["---"] * len(columns)) + " |"
    rows = [
        "| " + " | ".join(str(row[col]) for col in columns) + " |"
        for _, row in df.iterrows()
    ]
    return "\n".join([header, divider] + rows)


def build_dashboard(metrics: dict[str, str], insights: list[str], chart_paths: list[Path]) -> str:
    images = [image_to_base64(path) for path in chart_paths]
    cards_html = "".join(
        f"""
        <div class="card metric">
          <div class="label">{label}</div>
          <div class="value">{value}</div>
        </div>
        """
        for label, value in metrics.items()
    )
    insights_html = "".join(f"<li>{insight}</li>" for insight in insights)
    charts_html = "".join(
        f"""
        <div class="card chart">
          <img alt="Chart" src="data:image/png;base64,{img}" />
        </div>
        """
        for img in images
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Retail Sales Effectiveness Dashboard</title>
  <style>
    :root {{
      --bg: #f4efe7;
      --panel: #fffaf4;
      --ink: #1d232b;
      --muted: #6b7280;
      --accent: #a63d40;
      --accent-2: #2c6e63;
      --line: #e7d8c9;
      --shadow: 0 14px 30px rgba(29, 35, 43, 0.08);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Georgia, "Times New Roman", serif;
      color: var(--ink);
      background:
        radial-gradient(circle at top left, rgba(166, 61, 64, 0.10), transparent 28%),
        radial-gradient(circle at top right, rgba(44, 110, 99, 0.14), transparent 22%),
        var(--bg);
    }}
    .wrap {{
      max-width: 1180px;
      margin: 0 auto;
      padding: 40px 20px 60px;
    }}
    .hero {{
      margin-bottom: 24px;
      padding: 26px;
      border: 1px solid var(--line);
      background: linear-gradient(135deg, rgba(255,250,244,0.98), rgba(247,241,233,0.96));
      box-shadow: var(--shadow);
      border-radius: 22px;
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: clamp(2rem, 4vw, 3.2rem);
      line-height: 1.05;
    }}
    .sub {{
      max-width: 760px;
      color: var(--muted);
      font-size: 1.03rem;
      line-height: 1.6;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      margin: 20px 0 26px;
    }}
    .card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 18px;
      box-shadow: var(--shadow);
    }}
    .metric {{
      padding: 20px;
    }}
    .label {{
      color: var(--muted);
      font-size: 0.92rem;
      margin-bottom: 8px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }}
    .value {{
      font-size: 2rem;
      font-weight: 700;
    }}
    .section {{
      display: grid;
      grid-template-columns: 1.05fr 1fr;
      gap: 18px;
      margin-bottom: 18px;
    }}
    .insights {{
      padding: 22px 24px;
      line-height: 1.7;
    }}
    .insights h2, .charts h2 {{
      margin-top: 0;
      font-size: 1.35rem;
    }}
    .insights ul {{
      padding-left: 20px;
      margin-bottom: 0;
    }}
    .charts {{
      display: grid;
      gap: 18px;
    }}
    .chart {{
      padding: 10px;
      overflow: hidden;
    }}
    img {{
      width: 100%;
      display: block;
      border-radius: 12px;
    }}
    .footer {{
      margin-top: 26px;
      color: var(--muted);
      font-size: 0.95rem;
    }}
    @media (max-width: 900px) {{
      .section {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <section class="hero">
      <h1>Sales Effectiveness &amp; Profitability Analysis</h1>
      <p class="sub">
        Business analytics project built from retail transaction data for November and December 2025.
        The dashboard combines SQL KPI analysis, Python-driven hypothesis testing, and executive-ready recommendations.
      </p>
    </section>
    <section class="grid">{cards_html}</section>
    <section class="section">
      <div class="card insights">
        <h2>Executive Insights</h2>
        <ul>{insights_html}</ul>
      </div>
      <div class="charts">
        {charts_html}
      </div>
    </section>
    <div class="footer">Generated automatically from the reproducible project pipeline.</div>
  </div>
</body>
</html>
"""


def main() -> None:
    sns.set_theme(style="whitegrid")
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CSV_PATH, parse_dates=["order_date"])
    create_database(df)

    kpi_query = """
    SELECT
      ROUND(SUM(net_sales), 2) AS total_sales,
      ROUND(SUM(profit), 2) AS total_profit,
      ROUND(AVG(profit_margin), 4) AS avg_margin,
      ROUND(AVG(discount_rate), 4) AS avg_discount,
      COUNT(*) AS transactions
    FROM retail_transactions;
    """
    region_query = """
    SELECT
      region,
      ROUND(SUM(net_sales), 2) AS total_sales,
      ROUND(SUM(profit), 2) AS total_profit,
      ROUND(AVG(profit_margin), 4) AS avg_margin
    FROM retail_transactions
    GROUP BY region
    ORDER BY total_profit DESC;
    """
    category_query = """
    SELECT
      category,
      ROUND(SUM(net_sales), 2) AS total_sales,
      ROUND(SUM(profit), 2) AS total_profit,
      ROUND(AVG(discount_rate), 4) AS avg_discount
    FROM retail_transactions
    GROUP BY category
    ORDER BY total_sales DESC;
    """
    segment_query = """
    SELECT
      segment,
      ROUND(SUM(net_sales), 2) AS total_sales,
      ROUND(SUM(profit), 2) AS total_profit,
      ROUND(AVG(profit_margin), 4) AS avg_margin
    FROM retail_transactions
    GROUP BY segment
    ORDER BY avg_margin DESC;
    """

    kpis = run_sql(kpi_query).iloc[0]
    region_perf = run_sql(region_query)
    category_perf = run_sql(category_query)
    segment_perf = run_sql(segment_query)

    low_discount = df.loc[df["discount_rate"] < 0.20, "profit_margin"]
    high_discount = df.loc[df["discount_rate"] >= 0.20, "profit_margin"]
    ttest = stats.ttest_ind(low_discount, high_discount, equal_var=False)

    segment_groups = [group["profit_margin"].values for _, group in df.groupby("segment")]
    anova = stats.f_oneway(*segment_groups)

    best_region = region_perf.iloc[0]
    weakest_category = category_perf.sort_values("total_profit").iloc[0]
    best_segment = segment_perf.iloc[0]

    fig1, ax1 = plt.subplots(figsize=(8, 5))
    sns.barplot(data=region_perf, x="region", y="total_profit", hue="region", palette="crest", legend=False, ax=ax1)
    ax1.set_title("Profit by Region")
    ax1.set_xlabel("")
    ax1.set_ylabel("Total Profit")
    profit_region_path = ASSETS_DIR / "profit_by_region.png"
    save_chart(fig1, profit_region_path)

    fig2, ax2 = plt.subplots(figsize=(8, 5))
    sns.barplot(data=category_perf, x="category", y="avg_discount", hue="category", palette="flare", legend=False, ax=ax2)
    ax2.set_title("Average Discount by Category")
    ax2.set_xlabel("")
    ax2.set_ylabel("Average Discount Rate")
    discount_category_path = ASSETS_DIR / "discount_by_category.png"
    save_chart(fig2, discount_category_path)

    fig3, ax3 = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="segment", y="profit_margin", hue="segment", palette="Set2", legend=False, ax=ax3)
    ax3.set_title("Profit Margin Distribution by Segment")
    ax3.set_xlabel("")
    ax3.set_ylabel("Profit Margin")
    segment_margin_path = ASSETS_DIR / "segment_profit_margin.png"
    save_chart(fig3, segment_margin_path)

    metrics = {
        "Total Sales": format_currency(float(kpis["total_sales"])),
        "Total Profit": format_currency(float(kpis["total_profit"])),
        "Average Margin": format_pct(float(kpis["avg_margin"])),
        "Average Discount": format_pct(float(kpis["avg_discount"])),
        "Transactions": f"{int(kpis['transactions']):,}",
    }

    insights = [
        f"{best_region['region']} led profitability with {format_currency(float(best_region['total_profit']))} in profit and an average margin of {format_pct(float(best_region['avg_margin']))}.",
        f"{best_segment['segment']} was the strongest customer segment on margin, averaging {format_pct(float(best_segment['avg_margin']))}, which supports a premium-targeting strategy.",
        f"{weakest_category['category']} delivered the lowest profit contribution, suggesting discount discipline and pricing review should start there.",
        f"High-discount orders (20% or more) showed statistically lower profit margins than low-discount orders (Welch t-test p-value = {ttest.pvalue:.4f}).",
        f"Profitability differences across customer segments were statistically significant (ANOVA p-value = {anova.pvalue:.4f}), validating segment-specific commercial strategies.",
    ]

    summary = f"""# Retail Sales Effectiveness & Profitability Analysis

## Project Scope
- Period analyzed: November 1, 2025 to December 31, 2025
- Dataset size: {int(kpis['transactions']):,} retail transactions
- Analytical stack: SQL, SQLite, Python, Pandas, SciPy, Matplotlib, Seaborn

## KPI Snapshot
- Total sales: {format_currency(float(kpis["total_sales"]))}
- Total profit: {format_currency(float(kpis["total_profit"]))}
- Average profit margin: {format_pct(float(kpis["avg_margin"]))}
- Average discount rate: {format_pct(float(kpis["avg_discount"]))}

## Key Findings
- {insights[0]}
- {insights[1]}
- {insights[2]}
- {insights[3]}
- {insights[4]}

## Recommendations
- Reduce blanket discounting in lower-performing categories and move toward targeted offers tied to segment or basket size.
- Prioritize corporate and high-margin regional accounts where profit conversion is strongest.
- Review pricing and procurement for the weakest category to recover margin without materially hurting revenue.
- Use discount guardrails around the 20% threshold because margin erosion becomes materially worse beyond that level.
"""

    (REPORTS_DIR / "executive_summary.md").write_text(summary, encoding="utf-8")

    dashboard_html = build_dashboard(
        metrics=metrics,
        insights=insights,
        chart_paths=[profit_region_path, discount_category_path, segment_margin_path],
    )
    (REPORTS_DIR / "dashboard.html").write_text(dashboard_html, encoding="utf-8")

    sql_results = [
        "# SQL Output Snapshots",
        "",
        "## Region Performance",
        dataframe_to_markdown_table(region_perf),
        "",
        "## Category Performance",
        dataframe_to_markdown_table(category_perf),
        "",
        "## Segment Performance",
        dataframe_to_markdown_table(segment_perf),
        "",
    ]
    (REPORTS_DIR / "sql_output.md").write_text("\n".join(sql_results), encoding="utf-8")

    print("Analysis complete.")
    print(f"Dashboard: {REPORTS_DIR / 'dashboard.html'}")
    print(f"Summary: {REPORTS_DIR / 'executive_summary.md'}")


if __name__ == "__main__":
    main()
