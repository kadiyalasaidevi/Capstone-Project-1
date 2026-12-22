# Data Dictionary - Mutual Fund Analytics

## dim_fund
| Column | Type | Meaning |
| amfi_code | INTEGER | Fund unique ID, Primary Key |
| scheme_name | TEXT | Fund name |
| fund_house | TEXT | AMC name like SBI, HDFC |
| category | TEXT | Large Cap, Small Cap, Mid Cap etc |
| expense_ratio_pct | REAL | Yearly charge %, 0.1% to 2.5% valid |

## fact_nav
| Column | Type | Meaning |
| amfi_code | INTEGER | Fund ID, Foreign Key to dim_fund |
| date | TEXT | NAV date |
| nav | REAL | Net Asset Value, > 0 |

## fact_transactions
| Column | Type | Meaning |
| investor_id | TEXT | Investor unique ID |
| transaction_date | TEXT | Transaction date |
| amfi_code | INTEGER | Fund ID |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Amount in Rupees, > 0 |
| state | TEXT | Investor state |
| kyc_status | TEXT | Verified / Pending |

## fact_performance
| Column | Type | Meaning |
| amfi_code | INTEGER | Fund ID, Primary Key |
| return_1yr_pct | REAL | 1 year return % |
| return_3yr_pct | REAL | 3 year return % |
| return_5yr_pct | REAL | 5 year return % |
| expense_ratio_pct | REAL | Yearly charge % |
| aum_crore | REAL | Total money in fund in Crores |