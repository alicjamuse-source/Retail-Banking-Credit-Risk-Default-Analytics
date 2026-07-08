CREATE TABLE applications (
    sk_id_curr INT PRIMARY KEY,
    target INT,
    name_contract_type VARCHAR(50),
    code_gender VARCHAR(10),
    amt_income_total NUMERIC(15, 2),
    amt_credit NUMERIC(15, 2),
    amt_annuity NUMERIC(15, 2),
    name_education_type VARCHAR(100),
    days_birth INT,
    days_employed INT
);

CREATE TABLE bureau (
    sk_id_bureau INT PRIMARY KEY,
    sk_id_curr INT,
    credit_active VARCHAR(50),
    days_credit INT,
    amt_credit_sum NUMERIC(15, 2),
    FOREIGN KEY (sk_id_curr) REFERENCES applications(sk_id_curr)
);

CREATE TABLE installments_payments (
    sk_id_prev INT,
    sk_id_curr INT,
    num_instalment_number INT,
    days_instalment INT,
    days_entry_payment INT,
    amt_instalment NUMERIC(15, 2),
    amt_payment NUMERIC(15, 2),
    FOREIGN KEY (sk_id_curr) REFERENCES applications(sk_id_curr)
);
