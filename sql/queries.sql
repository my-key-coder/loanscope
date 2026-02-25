-- ============================================================
-- LOANSCOPE - BUSINESS SQL QUERIES
-- ============================================================
-- Author: [Your Name]
-- Purpose: Analyze loan performance, risk factors, and trends
-- ============================================================

-- ============================================================
-- 1. OVERVIEW & KEY METRICS
-- ============================================================

-- Total loans, default rate, total amount funded
SELECT 
    COUNT(*) as total_loans,
    SUM(is_default) as total_defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(SUM(funded_amnt) / 1000000 AS NUMERIC), 2) as total_funded_millions,
    ROUND(CAST(AVG(funded_amnt) AS NUMERIC), 2) as avg_loan_amount
FROM loans;


-- ============================================================
-- 2. DEFAULT RATE BY LOAN GRADE
-- ============================================================

-- Which loan grades have the highest default rates?
SELECT 
    grade,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(int_rate) AS NUMERIC), 2) as avg_interest_rate
FROM loans
GROUP BY grade
ORDER BY grade;


-- ============================================================
-- 3. DEFAULT RATE BY LOAN PURPOSE
-- ============================================================

-- What are people borrowing for, and which purposes default most?
SELECT 
    purpose,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(loan_amnt) AS NUMERIC), 2) as avg_loan_amount
FROM loans
GROUP BY purpose
ORDER BY default_rate_pct DESC
LIMIT 10;


-- ============================================================
-- 4. ROI ANALYSIS BY LOAN GRADE
-- ============================================================

-- Calculate estimated ROI per grade (interest earned vs losses)
SELECT 
    grade,
    COUNT(*) as total_loans,
    ROUND(CAST(AVG(int_rate) AS NUMERIC), 2) as avg_interest_rate,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    -- Simple ROI estimate: avg interest - (default rate * 100)
    ROUND(CAST(AVG(int_rate) - (AVG(is_default) * 100) AS NUMERIC), 2) as estimated_roi
FROM loans
GROUP BY grade
ORDER BY grade;


-- ============================================================
-- 5. INCOME VS DEFAULT RATE
-- ============================================================

-- Do higher income borrowers default less?
SELECT 
    income_bucket,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(dti) AS NUMERIC), 2) as avg_dti
FROM loans
WHERE income_bucket IS NOT NULL
GROUP BY income_bucket
ORDER BY 
    CASE income_bucket
        WHEN '<50K' THEN 1
        WHEN '50-75K' THEN 2
        WHEN '75-100K' THEN 3
        WHEN '100-150K' THEN 4
        WHEN '150K+' THEN 5
    END;


-- ============================================================
-- 6. DTI (DEBT-TO-INCOME) ANALYSIS
-- ============================================================

-- How does DTI ratio correlate with defaults?
SELECT 
    dti_bucket,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(annual_inc) AS NUMERIC), 2) as avg_income
FROM loans
WHERE dti_bucket IS NOT NULL
GROUP BY dti_bucket
ORDER BY 
    CASE dti_bucket
        WHEN '0-10%' THEN 1
        WHEN '10-20%' THEN 2
        WHEN '20-30%' THEN 3
        WHEN '30-40%' THEN 4
        WHEN '40%+' THEN 5
    END;


-- ============================================================
-- 7. LOAN PERFORMANCE OVER TIME
-- ============================================================

-- Year-over-year loan volume and default trends
SELECT 
    EXTRACT(YEAR FROM issue_d)::INTEGER as year,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(SUM(funded_amnt) / 1000000 AS NUMERIC), 2) as total_funded_millions
FROM loans
WHERE issue_d IS NOT NULL
GROUP BY EXTRACT(YEAR FROM issue_d)
ORDER BY year;


-- ============================================================
-- 8. HOME OWNERSHIP VS DEFAULT RATE
-- ============================================================

-- Does owning a home correlate with lower default rates?
SELECT 
    home_ownership,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(annual_inc) AS NUMERIC), 2) as avg_income
FROM loans
GROUP BY home_ownership
ORDER BY default_rate_pct DESC;


-- ============================================================
-- 9. EMPLOYMENT LENGTH ANALYSIS
-- ============================================================

-- Does longer employment reduce default risk?
SELECT 
    emp_length,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct
FROM loans
WHERE emp_length IS NOT NULL
GROUP BY emp_length
ORDER BY default_rate_pct DESC;


-- ============================================================
-- 10. HIGH-RISK BORROWER PROFILE
-- ============================================================

-- What does a high-risk borrower look like?
SELECT 
    grade,
    dti_bucket,
    income_bucket,
    home_ownership,
    COUNT(*) as high_risk_loans,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct
FROM loans
WHERE 
    is_default = 1
    AND grade IN ('E', 'F', 'G')
GROUP BY grade, dti_bucket, income_bucket, home_ownership
HAVING COUNT(*) > 100
ORDER BY default_rate_pct DESC
LIMIT 10;


-- ============================================================
-- 11. LOAN SIZE VS DEFAULT RATE
-- ============================================================

-- Do larger loans default more often?
SELECT 
    loan_size,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(loan_amnt) AS NUMERIC), 2) as avg_loan_amount
FROM loans
WHERE loan_size IS NOT NULL
GROUP BY loan_size
ORDER BY 
    CASE loan_size
        WHEN 'Small' THEN 1
        WHEN 'Medium' THEN 2
        WHEN 'Large' THEN 3
        WHEN 'X-Large' THEN 4
    END;


-- ============================================================
-- 12. INTEREST RATE BUCKETS VS DEFAULTS
-- ============================================================

-- Higher interest = higher risk. Is this true?
SELECT 
    int_rate_bucket,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct,
    ROUND(CAST(AVG(int_rate) AS NUMERIC), 2) as avg_interest_rate
FROM loans
WHERE int_rate_bucket IS NOT NULL
GROUP BY int_rate_bucket
ORDER BY 
    CASE int_rate_bucket
        WHEN 'Low' THEN 1
        WHEN 'Medium' THEN 2
        WHEN 'High' THEN 3
        WHEN 'Very High' THEN 4
    END;


-- ============================================================
-- 13. TOP 10 RISKIEST LOAN COMBINATIONS
-- ============================================================

-- Which loan profile combos have highest default rates?
SELECT 
    grade,
    purpose,
    dti_bucket,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct
FROM loans
WHERE dti_bucket IS NOT NULL
GROUP BY grade, purpose, dti_bucket
HAVING COUNT(*) > 500  -- only statistically significant groups
ORDER BY default_rate_pct DESC
LIMIT 10;


-- ============================================================
-- 14. CREDIT UTILIZATION ANALYSIS
-- ============================================================

-- Does high credit utilization predict defaults?
SELECT 
    CASE 
        WHEN credit_util_ratio < 0.3 THEN 'Low (<30%)'
        WHEN credit_util_ratio < 0.6 THEN 'Medium (30-60%)'
        WHEN credit_util_ratio < 0.9 THEN 'High (60-90%)'
        ELSE 'Very High (90%+)'
    END as credit_util_category,
    COUNT(*) as total_loans,
    SUM(is_default) as defaults,
    ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2) as default_rate_pct
FROM loans
WHERE credit_util_ratio IS NOT NULL
GROUP BY 
    CASE 
        WHEN credit_util_ratio < 0.3 THEN 'Low (<30%)'
        WHEN credit_util_ratio < 0.6 THEN 'Medium (30-60%)'
        WHEN credit_util_ratio < 0.9 THEN 'High (60-90%)'
        ELSE 'Very High (90%+)'
    END
ORDER BY default_rate_pct;


-- ============================================================
-- 15. SUMMARY: KEY INSIGHTS FOR BUSINESS
-- ============================================================

-- Create a summary view for executives
CREATE OR REPLACE VIEW loan_performance_summary AS
SELECT 
    'Overall Portfolio' as metric_name,
    COUNT(*)::TEXT as value
FROM loans
UNION ALL
SELECT 'Total Defaults', SUM(is_default)::TEXT FROM loans
UNION ALL
SELECT 'Default Rate %', ROUND(CAST(AVG(is_default) * 100 AS NUMERIC), 2)::TEXT FROM loans
UNION ALL
SELECT 'Total Funded ($M)', ROUND(CAST(SUM(funded_amnt) / 1000000 AS NUMERIC), 2)::TEXT FROM loans
UNION ALL
SELECT 'Avg Loan Amount', ROUND(CAST(AVG(loan_amnt) AS NUMERIC), 2)::TEXT FROM loans
UNION ALL
SELECT 'Avg Interest Rate %', ROUND(CAST(AVG(int_rate) AS NUMERIC), 2)::TEXT FROM loans;

-- View the summary
SELECT * FROM loan_performance_summary;