-- BigQuery-style customer segmentation
WITH user_metrics AS (
  SELECT
    c.customer_id,
    c.signup_month,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount) AS total_amount,
    MAX(t.transaction_date) AS last_transaction_date
  FROM `project.dataset.customers` c
  LEFT JOIN `project.dataset.transactions` t
    ON c.customer_id = t.customer_id
  GROUP BY c.customer_id, c.signup_month
)
SELECT
  customer_id,
  signup_month,
  total_transactions,
  total_amount,
  CASE
    WHEN total_amount >= 12000 THEN 'High Value'
    WHEN total_transactions <= 2 THEN 'Low Engagement'
    ELSE 'Regular'
  END AS segment_flag
FROM user_metrics;
