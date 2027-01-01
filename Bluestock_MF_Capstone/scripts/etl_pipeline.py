import pandas as pd
import glob
from sqlalchemy import create_engine
engine = create_engine('sqlite:///bluestock_mf.db')

nav = pd.read_csv('data/raw/02_nav_history.csv')
nav['date'] = pd.to_datetime(nav['date'])
nav = nav.sort_values(['amfi_code','date']).drop_duplicates(subset=['amfi_code','date'])
nav['nav'] = nav.groupby('amfi_code')['nav'].ffill()
nav = nav[nav['nav'] > 0]
nav.to_csv('data/processed/nav_history_clean.csv', index=False)
nav.to_sql('fact_nav', engine, if_exists='replace', index=False)
print("nav:", len(nav))

txn = pd.read_csv('data/raw/08_investor_transactions.csv')
txn['transaction_type'] = txn['transaction_type'].str.strip().str.title()
txn['transaction_date'] = pd.to_datetime(txn['transaction_date'])
txn = txn[txn['amount_inr'] > 0]
txn.to_csv('data/processed/investor_transactions_clean.csv', index=False)
txn.to_sql('fact_transactions', engine, if_exists='replace', index=False)
print("txn:", len(txn))

fm = pd.read_csv('data/raw/01_fund_master.csv')
fm['expense_flag'] = ~fm['expense_ratio_pct'].between(0.1, 2.5)
fm.to_csv('data/processed/fund_master_clean.csv', index=False)
fm.to_sql('dim_fund', engine, if_exists='replace', index=False)
print("fund:", len(fm))

perf = pd.read_csv('data/raw/07_scheme_performance.csv')
perf['is_anomaly'] = (perf['return_1yr_pct'].abs() > 100)
perf['expense_flag'] = ~perf['expense_ratio_pct'].between(0.1, 2.5)
perf.to_csv('data/processed/scheme_performance_clean.csv', index=False)
perf.to_sql('fact_performance', engine, if_exists='replace', index=False)
print("perf:", len(perf))

for num, name in [('03','aum_by_fund_house'),('04','monthly_sip_inflows'),('05','category_inflows'),('06','industry_folio_count'),('09','portfolio_holdings'),('10','benchmark_indices')]:
    f = glob.glob(f'data/raw/*{num}_{name}.csv')[0]
    df = pd.read_csv(f)
    df = df.drop_duplicates()
    df.to_csv(f'data/processed/{name}_clean.csv', index=False)
    df.to_sql(name, engine, if_exists='replace', index=False)
    print(name, len(df))

print("DONE!")