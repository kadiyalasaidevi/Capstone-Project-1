import pandas as pd
var_df = pd.read_csv('var_cvar_report.csv')
def recommend(risk_appetite):
    d = var_df[var_df['risk_grade'].str.lower()==risk_appetite.lower()]
    return d.sort_values('Sharpe', ascending=False).head(3)
if __name__ == '__main__':
    risk = input('Enter risk appetite (Low / Moderate / High): ')
    print(recommend(risk).to_string(index=False))
