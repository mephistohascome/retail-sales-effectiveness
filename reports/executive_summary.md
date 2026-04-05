# Retail Sales Effectiveness & Profitability Analysis

## Project Scope
- Period analyzed: November 1, 2025 to December 31, 2025
- Dataset size: 5,000 retail transactions
- Analytical stack: SQL, SQLite, Python, Pandas, SciPy, Matplotlib, Seaborn

## KPI Snapshot
- Total sales: $8,118,135
- Total profit: $1,689,380
- Average profit margin: 19.5%
- Average discount rate: 16.2%

## Key Findings
- East led profitability with $461,335 in profit and an average margin of 20.2%.
- Corporate was the strongest customer segment on margin, averaging 23.1%, which supports a premium-targeting strategy.
- Office Supplies delivered the lowest profit contribution, suggesting discount discipline and pricing review should start there.
- High-discount orders (20% or more) showed statistically lower profit margins than low-discount orders (Welch t-test p-value = 0.0000).
- Profitability differences across customer segments were statistically significant (ANOVA p-value = 0.0000), validating segment-specific commercial strategies.

## Recommendations
- Reduce blanket discounting in lower-performing categories and move toward targeted offers tied to segment or basket size.
- Prioritize corporate and high-margin regional accounts where profit conversion is strongest.
- Review pricing and procurement for the weakest category to recover margin without materially hurting revenue.
- Use discount guardrails around the 20% threshold because margin erosion becomes materially worse beyond that level.
