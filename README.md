# Customer Segmentation & Retention Analysis

A product and business analytics project that uses SQL, Python, and BigQuery-style queries to study customer segments, retention trends, inactive users, and engagement behavior over time.

## Project Goal
To identify high-value users, low-engagement segments, and retention patterns that can support product decisions and customer strategy.

## Questions Answered
- Which users are high-value or low-engagement?
- What does monthly retention look like?
- Which segments are growing or dropping off?
- Which users show churn risk?

## Tech Stack
- Python
- SQL
- BigQuery-style SQL
- Pandas
- Matplotlib

## Folder Structure
```text
customer-segmentation-retention-analysis/
|-- data/
|   |-- raw/
|   |   |-- customers.csv
|   |   |-- transactions.csv
|   |   `-- monthly_activity.csv
|-- sql/
|   |-- bigquery_segmentation.sql
|   `-- bigquery_retention.sql
|-- src/
|   |-- generate_sample_data.py
|   `-- retention_analysis.py
|-- outputs/
|   |-- customer_segment_flags.csv
|   |-- monthly_retention_summary.csv
|   `-- retention_trend_chart.png
|-- dashboard/
|   `-- reporting_notes.md
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Deliverables
- Segment flags for high-value and low-engagement users
- Monthly cohort-style retention table
- Inactive user identification logic
- Retention trend chart

## How to Run
```bash
pip install -r requirements.txt
python src/generate_sample_data.py
python src/retention_analysis.py
```

## Resume Alignment
This project supports claims around:
- Customer segmentation
- Retention analysis
- User behavior analysis
- BigQuery reporting workflows
- Insight generation for business decisions
