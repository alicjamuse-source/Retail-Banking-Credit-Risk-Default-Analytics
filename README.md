# Retail Banking Credit Risk & Default Analytics Pipeline

An end-to-end data engineering and business intelligence project designed to analyze credit risk and predict loan default patterns. This project builds a complete data pipeline that extracts raw data from Kaggle, loads it into a secure local **PostgreSQL relational database**, flattens complex transactional histories using **Python (Pandas)**, and visualizes interactive risk patterns inside **Power BI**.

---

## Dashboard Overview

![Credit Risk Dashboard](assets/dashboard_main.png) 

### Key Business Insights Delivered:
* **Portfolio Scale:** Monitored a base of **50,000 independent applications**, identifying an underlying baseline default rate of **8.07%** (4,000 cases).
* **Demographic Vulnerabilities:** Identified a massive risk discrepancy by gender; **male applicants show a significantly higher default rate (10.26%)** compared to female applicants (6.90%). 
* **Educational Correlatives:** Discovered that risk scales inversely with education. **Lower secondary education** profiles yield the highest risk of default (11.77%), whereas academic degree holders demonstrate near-zero risk.
* **Risk Clustering:** The income vs. credit analysis reveals a high-density default zone concentrated entirely among lower-income bands requesting credits under \$1.5M.

### 🔄 Interactive Drill-Down Analysis
*Clicking into specific demographics on the interactive dashboard shifts cross-filtered data to expose niche risk profiles.*
![Female Filtering Analysis](assets/dashboard_female.png)
![Education Risk Analysis](assets/dashboard_education.png)

---

## 🛠️ Tech Stack & Architecture

* **Database Storage:** PostgreSQL
* **Data Pipelines & ETL:** Python (Pandas, SQLAlchemy)
* **Environment Security:** Python-dotenv (Secure Password Injection via `.env`)
* **Exploratory Querying:** SQL
* **Business Intelligence:** Power BI Desktop

---

## 📂 Project Directory Structure

```text
├── .env                        # Encrypted environment credentials (hidden)
├── .gitignore                  # Git instructions (prevents heavy CSV push)
├── schema.sql                  # PostgreSQL structural setup for applications, bureau, and installments
├── load_data.py                # Python ETL script for relational ingestion
├── eda_queries.sql             # SQL Exploratory Data Analysis suite
├── engineer_features.py        # Python script handling feature engineering and matrix merging
├── summary_analysis_data.csv   # Unified master matrix exported for Power BI 
├── Credit_Risk_Dashboard.pbix  # Interactive Power BI visual report
└── assets/                     # Visual dashboard screenshots for documentation