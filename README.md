# Bluestock Mutual Fund Capstone Project

This project analyzes Mutual Fund data to understand investor behaviour,
fund performance, and portfolio trends using SQL, Python, and Power BI.

Project Structure

bluestock_mf_capstone/
├── data/
│   ├── raw/ - original files
│   ├── processed/ - cleaned CSVs
│   └── db/ - bluestock_mf.db
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
├── scripts/
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   ├── compute_metrics.py
│   └── recommender.py
├── sql/
│   ├── schema.sql
│   └── queries.sql
├── dashboard/
│   └── bluestock_mf.pbix
├── reports/
│   ├── Final_Report.pdf
│   └── Presentation.pptx
└── README.md

How to Run
1. Create database using sql/schema.sql
2. Run scripts/etl_pipeline.py to load cleaned data
3. Run queries from sql/queries.sql for analysis
4. Open dashboard/bluestock_mf.pbix for Power BI visuals

Tools Used
Python | SQL | SQLite | Excel | Power BI

Key Learnings
- How to clean real-world Mutual Fund data
- How to write SQL queries for business questions
- How to build dashboards and share insights
Author
Kadiyala Saidevi
Bluestock Fintech - Data Analysis Internship
