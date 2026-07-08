import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load the hidden variables from your .env file
load_dotenv()
db_password = os.getenv("DB_PASSWORD")

# Secure connection string using the variable
DATABASE_URL = f"postgresql://postgres:{db_password}@localhost:5432/home_credit_risk"
engine = create_engine(DATABASE_URL)

print("Secure connection established! Starting data import.")

# 3. Read a clean 50,000 row sample of the files
print("Reading application_train.csv.")
df_app = pd.read_csv('application_train.csv', nrows=50000)

print("Reading bureau.csv.")
df_bureau = pd.read_csv('bureau.csv', nrows=50000)

print("Reading installments_payments.csv.")
df_inst = pd.read_csv('installments_payments.csv', nrows=50000)

# Standardize all CSV column names to lowercase immediately
df_app.columns = [c.lower() for c in df_app.columns]
df_bureau.columns = [c.lower() for c in df_bureau.columns]
df_inst.columns = [c.lower() for c in df_inst.columns]

# Define the columns we want and create the filtered dataframes
app_cols = ['sk_id_curr', 'target', 'name_contract_type', 'code_gender', 'amt_income_total', 'amt_credit', 'amt_annuity', 'name_education_type', 'days_birth', 'days_employed']
bureau_cols = ['sk_id_bureau', 'sk_id_curr', 'credit_active', 'days_credit', 'amt_credit_sum']
inst_cols = ['sk_id_prev', 'sk_id_curr', 'num_instalment_number', 'days_instalment', 'days_entry_payment', 'amt_instalment', 'amt_payment']

df_app_filtered = df_app[app_cols]
df_bureau_filtered = df_bureau[bureau_cols]
df_inst_filtered = df_inst[inst_cols]

# Only keep rows where the customer exists in applications
existing_customers = df_app_filtered['sk_id_curr'].unique()

df_bureau_clean = df_bureau_filtered[df_bureau_filtered['sk_id_curr'].isin(existing_customers)]
df_inst_clean = df_inst_filtered[df_inst_filtered['sk_id_curr'].isin(existing_customers)]

# Push clean, matching data directly into the existing SQL tables
print("Writing data to PostgreSQL.")
df_app_filtered.to_sql('applications', engine, if_exists='append', index=False)

print(f"Uploading {len(df_bureau_clean)} matching rows to bureau table.")
df_bureau_clean.to_sql('bureau', engine, if_exists='append', index=False)

print(f"Uploading {len(df_inst_clean)} matching rows to installments table.")
df_inst_clean.to_sql('installments_payments', engine, if_exists='append', index=False)

print("Data filtered and loaded into all tables.")