CREATE TABLE dim_fund (amfi_code INTEGER PRIMARY KEY, scheme_name TEXT, category TEXT, expense_ratio_pct REAL);
CREATE TABLE fact_nav (amfi_code INTEGER, date TEXT, nav REAL);
CREATE TABLE fact_transactions (investor_id TEXT, transaction_date TEXT, amfi_code INTEGER, transaction_type TEXT, amount_inr REAL, state TEXT, kyc_status TEXT);
CREATE TABLE fact_performance (amfi_code INTEGER PRIMARY KEY, return_1yr_pct REAL, return_3yr_pct REAL, expense_ratio_pct REAL);