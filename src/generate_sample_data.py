from pathlib import Path
import random
from datetime import datetime, timedelta
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / 'data' / 'raw'
RAW_DIR.mkdir(parents=True, exist_ok=True)

random.seed(21)
start_date = datetime(2025, 1, 1)
customers = []
transactions = []
monthly_activity = []

for i in range(1, 181):
    customer_id = f'R{i:04d}'
    signup_date = start_date + timedelta(days=random.randint(0, 59))
    signup_month = signup_date.strftime('%Y-%m')
    customers.append([customer_id, signup_date.date(), signup_month])

    total_txns = random.randint(1, 10)
    total_amount = 0
    active_months = set()

    for j in range(total_txns):
        txn_date = signup_date + timedelta(days=random.randint(0, 95))
        amount = round(random.uniform(250, 3200), 2)
        total_amount += amount
        transactions.append([f'RT{i:04d}_{j+1}', customer_id, txn_date.date(), amount])
        active_months.add(txn_date.strftime('%Y-%m'))

    signup_month_dt = datetime.strptime(signup_month + '-01', '%Y-%m-%d')
    for offset in range(4):
        month_value = (signup_month_dt + pd.DateOffset(months=offset)).strftime('%Y-%m')
        is_active = month_value in active_months or (offset == 0)
        monthly_activity.append([customer_id, signup_month, month_value, int(is_active)])

pd.DataFrame(customers, columns=['customer_id', 'signup_date', 'signup_month']).to_csv(RAW_DIR / 'customers.csv', index=False)
pd.DataFrame(transactions, columns=['transaction_id', 'customer_id', 'transaction_date', 'amount']).to_csv(RAW_DIR / 'transactions.csv', index=False)
pd.DataFrame(monthly_activity, columns=['customer_id', 'signup_month', 'activity_month', 'is_active']).to_csv(RAW_DIR / 'monthly_activity.csv', index=False)

print('Sample data created in data/raw/')
