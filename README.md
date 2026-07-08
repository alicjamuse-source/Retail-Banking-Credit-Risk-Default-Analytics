# Retail Banking Credit Risk & Default Analytics Pipeline

An end-to-end data engineering and business intelligence project designed to analyze credit risk and identify loan default patterns. This project builds a complete data pipeline that extracts raw data, loads it into a secure local **PostgreSQL relational database**, flattens complex transactional histories using **Python (Pandas)**, and visualizes interactive risk patterns inside **Power BI**.
---

## Dashboard Overview

![Credit Risk Dashboard](assets/dashboard_main.png) 
---
### Business Case & Insights:
The objective of this analysis is to evaluate underwriting risk and identify critical borrower demographics that correlate with loan defaults. Based on the 50,000-row portfolio sample, the 
baseline default rate is **8.07%** (4,000 cases).

### Strategic Recommendations for Underwriting:
* **Tighten Approvals for Male Applicants:** Analysis shows a distinct risk discrepancy by gender; **male applicants default at a significantly higher rate (10.26%)** compared to females (6.90%). Underwriting engines should weigh risk thresholds tighter on solo male applicants.
* **Revise Risk Matrix for Lower Education Tiers:** Loan default rates scale inversely with formal education. **Lower secondary education** profiles yield the highest default rate (11.77%), whereas academic degree holders demonstrate near-zero risk. 
* **Cap Credit Exposures Under $1.5M for Low-Income Brackets:** The income-vs.-credit scatter profile isolates a high-density default zone concentrated entirely among lower-income bands requesting mid-tier credits. Capping maximum loan limits relative to a stricter credit-to-income ratio in this segment will protect capital reserves.

### Interactive Drill-Down Analysis
*Clicking into specific demographics on the interactive dashboard shifts cross-filtered data to expose niche risk profiles.*
![Female Filtering Analysis](assets/dashboard_female.png)
![Education Risk Analysis](assets/dashboard_education.png)

---

## Tech Stack & Architecture

* **Database Storage:** PostgreSQL
* **Data Pipelines & ETL:** Python (Pandas, SQLAlchemy)
* **Environment Security:** Python-dotenv (Secure Password Injection via `.env`)
* **Exploratory Querying:** SQL
* **Business Intelligence:** Power BI Desktop

---

## Project Directory Structure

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

> **Portfolio Note:** The data is fully cached inside the `Credit_Risk_Dashboard.pbix` file. You can download and open the file to explore the interactive dashboard instantly without needing to configure the underlying PostgreSQL database.