import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Connect to PostgreSQL Database
load_dotenv()
db_password = os.getenv("DB_PASSWORD")
DATABASE_URL = f"postgresql://postgres:{db_password}@localhost:5432/home_credit_risk"
engine = create_engine(DATABASE_URL)

print("Connected to database. Pulling relational tables into Python.")

# Extract the tables into Pandas DataFrames
df_app = pd.read_sql("SELECT * FROM applications", engine)
df_bureau = pd.read_sql("SELECT * FROM bureau", engine)
df_inst = pd.read_sql("SELECT * FROM installments_payments", engine)

print(f"Data Loaded successfully: {len(df_app)} applications, {len(df_bureau)} bureau logs, {len(df_inst)} payments.")

print("\nEngineering features (Flattening historical records)")

# Flatten the Bureau Table 
# For each customer, counting their total past loans and finding the maximum amount they ever borrowed
bureau_agg = df_bureau.groupby('sk_id_curr').agg(
    total_past_loans=('sk_id_bureau', 'count'),
    max_past_loan_amount=('amt_credit_sum', 'max')
).reset_index()

# Flatten the Installments Payments Table
# For each customer, finding their average required payment and average actual paid amount
inst_agg = df_inst.groupby('sk_id_curr').agg(
    avg_required_installment=('amt_instalment', 'mean'),
    avg_actual_payment=('amt_payment', 'mean')
).reset_index()

# Merge the flattened historical summaries back into the primary applications dataframe
print("🔗 Merging aggregated matrices into a single consolidated master dataset...")
df_master = df_app.merge(bureau_agg, on='sk_id_curr', how='left')
df_master = df_master.merge(inst_agg, on='sk_id_curr', how='left')

# Fill in the missing gaps 
# If a customer had no past loans or installments, their values will show up as NaN (null). 
# We replace those specific missing flags with 0.
df_master['total_past_loans'] = df_master['total_past_loans'].fillna(0)
df_master['max_past_loan_amount'] = df_master['max_past_loan_amount'].fillna(0)
df_master['avg_required_installment'] = df_master['avg_required_installment'].fillna(0)
df_master['avg_actual_payment'] = df_master['avg_actual_payment'].fillna(0)

# Saving the master matrix back into the PostgreSQL database as a new table
print("Writing engineered master dataset back into PostgreSQL.")
df_master.to_sql('summary_analysis_data', engine, if_exists='replace', index=False)

# Saving locally for Power BI use
print("Generating local CSV copy for Power BI Service")
df_master.to_csv('summary_analysis_data.csv', index=False)

print("\nSuccess! 'summary_analysis_data' table created and local CSV file generated.")
print(f"Final shape of analysis dataset: {df_master.shape[0]} rows and {df_master.shape[1]} features.")