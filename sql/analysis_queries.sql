-- KPI overview
SELECT
  ROUND(SUM(net_sales), 2) AS total_sales,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND(AVG(profit_margin), 4) AS avg_profit_margin,
  ROUND(AVG(discount_rate), 4) AS avg_discount_rate,
  COUNT(*) AS transaction_count
FROM retail_transactions;

-- Regional performance
SELECT
  region,
  ROUND(SUM(net_sales), 2) AS total_sales,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND(AVG(profit_margin), 4) AS avg_profit_margin
FROM retail_transactions
GROUP BY region
ORDER BY total_profit DESC;

-- Category effectiveness
SELECT
  category,
  ROUND(SUM(net_sales), 2) AS total_sales,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND(AVG(discount_rate), 4) AS avg_discount_rate
FROM retail_transactions
GROUP BY category
ORDER BY total_sales DESC;

-- Segment profitability
SELECT
  segment,
  ROUND(SUM(net_sales), 2) AS total_sales,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND(AVG(profit_margin), 4) AS avg_profit_margin
FROM retail_transactions
GROUP BY segment
ORDER BY avg_profit_margin DESC;

-- Discount band analysis
SELECT
  CASE
    WHEN discount_rate < 0.10 THEN 'Low Discount'
    WHEN discount_rate < 0.20 THEN 'Moderate Discount'
    ELSE 'High Discount'
  END AS discount_band,
  COUNT(*) AS orders,
  ROUND(AVG(profit_margin), 4) AS avg_profit_margin,
  ROUND(SUM(profit), 2) AS total_profit
FROM retail_transactions
GROUP BY discount_band
ORDER BY avg_profit_margin DESC;
