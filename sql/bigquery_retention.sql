-- BigQuery-style monthly retention query
WITH activity AS (
  SELECT
    customer_id,
    signup_month,
    activity_month
  FROM `project.dataset.monthly_activity`
),
cohorts AS (
  SELECT
    signup_month,
    activity_month,
    COUNT(DISTINCT customer_id) AS active_users
  FROM activity
  GROUP BY signup_month, activity_month
)
SELECT
  signup_month,
  activity_month,
  active_users
FROM cohorts
ORDER BY signup_month, activity_month;
