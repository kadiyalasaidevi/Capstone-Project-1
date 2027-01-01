-- 1. Top 5 funds by AUM
SELECT fund_house, MAX(aum_crore) as max_aum FROM aum_by_fund_house GROUP BY fund_house ORDER BY max_aum DESC LIMIT 5;
-- 2. Average NAV per month
SELECT strftime('%Y-%m', date) as month, AVG(nav) as avg_nav FROM fact_nav GROUP BY month ORDER BY month;
-- 3. SIP YoY growth
SELECT strftime('%Y', month) as year, SUM(sip_inflow_crore) as total_sip FROM monthly_sip_inflows GROUP BY year;
-- 4. Transactions by state
SELECT state, COUNT(*) as txn_count, SUM(amount_inr) as total_amount FROM fact_transactions GROUP BY state ORDER BY total_amount DESC;
-- 5. Funds with expense_ratio < 1%
SELECT scheme_name, expense_ratio_pct FROM dim_fund WHERE expense_ratio_pct < 1;
-- 6. Top 5 funds by 1yr return
SELECT scheme_name, return_1yr_pct FROM fact_performance ORDER BY return_1yr_pct DESC LIMIT 5;
-- 7. Average return by category
SELECT category, AVG(return_3yr_pct) as avg_3yr FROM dim_fund JOIN fact_performance ON dim_fund.amfi_code = fact_performance.amfi_code GROUP BY category;
-- 8. KYC status count
SELECT kyc_status, COUNT(*) FROM fact_transactions GROUP BY kyc_status;
-- 9. Transaction type wise total
SELECT transaction_type, COUNT(*), SUM(amount_inr) FROM fact_transactions GROUP BY transaction_type;
-- 10. Category inflows
SELECT category, SUM(net_inflow_crore) as total_inflow FROM category_inflows GROUP BY category ORDER BY total_inflow DESC;