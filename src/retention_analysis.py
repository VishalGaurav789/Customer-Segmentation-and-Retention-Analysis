from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / 'data' / 'raw'
OUTPUT_DIR = BASE_DIR / 'outputs'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

customers = pd.read_csv(RAW_DIR / 'customers.csv')
transactions = pd.read_csv(RAW_DIR / 'transactions.csv', parse_dates=['transaction_date'])
monthly_activity = pd.read_csv(RAW_DIR / 'monthly_activity.csv')

user_metrics = (
    transactions.groupby('customer_id')
    .agg(total_transactions=('transaction_id', 'count'), total_amount=('amount', 'sum'), last_transaction_date=('transaction_date', 'max'))
    .reset_index()
)
segment_flags = customers.merge(user_metrics, on='customer_id', how='left')
segment_flags['segment_flag'] = segment_flags.apply(
    lambda row: 'High Value' if row['total_amount'] >= 12000 else ('Low Engagement' if row['total_transactions'] <= 2 else 'Regular'),
    axis=1,
)
segment_flags.to_csv(OUTPUT_DIR / 'customer_segment_flags.csv', index=False)

retention = (
    monthly_activity[monthly_activity['is_active'] == 1]
    .groupby(['signup_month', 'activity_month'])['customer_id']
    .nunique()
    .reset_index(name='active_users')
)
cohort_sizes = monthly_activity[monthly_activity['activity_month'] == monthly_activity['signup_month']].groupby('signup_month')['customer_id'].nunique().reset_index(name='cohort_size')
retention = retention.merge(cohort_sizes, on='signup_month', how='left')
retention['retention_rate_pct'] = (retention['active_users'] / retention['cohort_size'] * 100).round(2)
retention.to_csv(OUTPUT_DIR / 'monthly_retention_summary.csv', index=False)

trend = retention.groupby('activity_month')['retention_rate_pct'].mean().reset_index()
plt.figure(figsize=(8, 5))
plt.plot(trend['activity_month'], trend['retention_rate_pct'], marker='o')
plt.title('Average Retention Trend by Activity Month')
plt.xlabel('Activity Month')
plt.ylabel('Retention Rate (%)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'retention_trend_chart.png')

print('Retention analysis complete. Outputs saved in outputs/')
