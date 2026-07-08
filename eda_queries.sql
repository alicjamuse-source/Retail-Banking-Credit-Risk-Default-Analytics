-- Check rows in Applications table
SELECT COUNT(*) AS total_applications FROM applications;

-- Check rows in Bureau table
SELECT COUNT(*) AS total_bureau_records FROM bureau;

-- Check rows in Installments table
SELECT COUNT(*) AS total_installments_records FROM installments_payments;

-- Check how many applicants have successfully paid their loans
SELECT 
    target, 
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percentage
FROM applications
GROUP BY target;

-- Check if risk is impacted by educational background
SELECT 
    name_education_type,
    COUNT(*) AS total_applicants,
    SUM(target) AS total_defaults,
    ROUND(AVG(target) * 100.0, 2) AS default_rate_percentage
FROM applications
GROUP BY name_education_type
ORDER BY default_rate_percentage DESC;

-- Checking if applicants who default take loans that are many times larger than their income
SELECT 
    target,
    ROUND(AVG(amt_income_total), 2) AS avg_income,
    ROUND(AVG(amt_credit), 2) AS avg_credit_amount,
    ROUND(AVG(amt_credit / NULLIF(amt_income_total, 0)), 2) AS credit_to_income_ratio
FROM applications
GROUP BY target;

--Investigate if an applicant's historical credit bureau records correlate with their current loan default risk
SELECT 
    a.target,
    COUNT(b.sk_id_bureau) AS total_past_loans,
    ROUND(AVG(b.amt_credit_sum), 2) AS avg_past_loan_amount
FROM applications a
INNER JOIN bureau b ON a.sk_id_curr = b.sk_id_curr
GROUP BY a.target;

