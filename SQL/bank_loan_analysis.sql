-- ============================================
-- SECTION 1 : BASIC ANALYSIS
-- ============================================
SELECT COUNT(*) AS Total_Loan_Applications
FROM loans_data;

SELECT loan_status,
       COUNT(*) AS Total_Loans
FROM loans_data
GROUP BY loan_status;

SELECT ROUND(SUM(loan_amount),2) AS Total_Loan_Amount
FROM loans_data;

SELECT ROUND(AVG(loan_amount),2) AS Average_Loan_Amount
FROM loans_data;

SELECT MIN(loan_amount) AS Minimum_Loan
FROM loans_data;

SELECT Max(loan_amount) AS Maximum_Loan
FROM loans_data;
-- section 2 Loan status analysis--
SELECT
loan_status,
COUNT(*) AS Total_Loans
FROM loans_data
GROUP BY loan_status
ORDER BY Total_Loans DESC;

SELECT
loan_status,
ROUND(AVG(interest_rate),2) AS Avg_Interest
FROM loans_data
GROUP BY loan_status;

SELECT
loan_status,
ROUND(AVG(loan_amount),2) AS Avg_Loan
FROM loans_data
GROUP BY loan_status;
-- section 3 State analysis --
SELECT
state,
COUNT(*) AS Applications
FROM loans_data
GROUP BY state
ORDER BY Applications DESC;

SELECT
state,
ROUND(SUM(loan_amount),2) AS Total_Loan
FROM loans_data
GROUP BY state
ORDER BY Total_Loan DESC;
-- section 4 Home ownership --
SELECT
homeownership,
COUNT(*) AS Total
FROM loans_data
GROUP BY homeownership;

SELECT
homeownership,
ROUND(AVG(loan_amount),2) AS Avg_Loan
FROM loans_data
GROUP BY homeownership;
-- section 5 Income Analysis --
SELECT
ROUND(AVG(annual_income),2) AS Average_Income
FROM loans_data;

SELECT
ROUND(MAX(annual_income),2) AS Highest_Income
FROM loans_data;

SELECT
ROUND(MIN(annual_income),2) AS Lowest_Income
FROM loans_data;


-- ============================================
-- SECTION 2 : ADVANCED ANALYSIS
-- ============================================
-- Employment Length Analysis --
SELECT
emp_length,
COUNT(*) AS Total_Loans
FROM loans_data
GROUP BY emp_length
ORDER BY emp_length;

-- Average Loan by Employment Length --
SELECT
emp_length,
ROUND(AVG(loan_amount),2) AS Avg_Loan
FROM loans_data
GROUP BY emp_length
ORDER BY Avg_Loan DESC;

-- Purpose-wise Loan Applications --
SELECT
loan_purpose,
COUNT(*) AS Total
FROM loans_data
GROUP BY loan_purpose
ORDER BY Total DESC;

-- Purpose-wise Average Loan --
SELECT
loan_purpose,
ROUND(AVG(loan_amount),2) AS Avg_Loan
FROM loans_data
GROUP BY loan_purpose
ORDER BY Avg_Loan DESC;

-- Grade-wise Loans --
SELECT
grade,
COUNT(*) AS Total
FROM loans_data
GROUP BY grade
ORDER BY grade;

-- Grade-wise Interest Rate --
SELECT
grade,
ROUND(AVG(interest_rate),2) AS Avg_Interest
FROM loans_data
GROUP BY grade;

-- Verified Income Distribution --
SELECT
verified_income,
COUNT(*) AS Total
FROM loans_data
GROUP BY verified_income;

-- Home Ownership vs Loan Amount --
SELECT
homeownership,
ROUND(SUM(loan_amount),2) AS Total_Loan
FROM loans_data
GROUP BY homeownership;

-- Top 10 Highest Loan Amounts --
SELECT
loan_amount,
annual_income,
state,
grade
FROM loans_data
ORDER BY loan_amount DESC
LIMIT 10;

-- Top 10 Highest Interest Rates --
SELECT
interest_rate,
loan_amount,
grade
FROM loans_data
ORDER BY interest_rate DESC
LIMIT 10;

-- Top 10 States by Average Loan Amount --
SELECT state,
       ROUND(AVG(loan_amount),2) AS avg_loan_amount
FROM loans_data
GROUP BY state
ORDER BY avg_loan_amount DESC
LIMIT 10;

-- Home Ownership Analysis --
SELECT homeownership,
       COUNT(*) AS total_loans,
       ROUND(AVG(loan_amount),2) AS avg_loan_amount
FROM loans_data
GROUP BY homeownership
ORDER BY total_loans DESC;

-- Average Annual Income by Employment Length --
SELECT emp_length,
       ROUND(AVG(annual_income),2) AS avg_income
FROM loans_data
GROUP BY emp_length
ORDER BY avg_income DESC;

-- Fully Paid vs Charged Off Loans --
SELECT loan_status,
       COUNT(*) AS total_loans
FROM loans_data
GROUP BY loan_status;

-- Top 5 Loan Purposes --
SELECT loan_purpose,
       COUNT(*) AS total_loans
FROM loans_data
GROUP BY loan_purpose
ORDER BY total_loans DESC
LIMIT 5;

-- High Debt-to-Income Borrowers --
SELECT emp_title,
       annual_income,
       debt_to_income
FROM loans_data
WHERE debt_to_income > 25
ORDER BY debt_to_income DESC;

-- Top 10 Highest Loan Amounts --
SELECT emp_title,
       loan_amount,
       annual_income
FROM loans_data
ORDER BY loan_amount DESC
LIMIT 10;

-- Ranking States by Loan Amount (Window Function) --
SELECT state,
       SUM(loan_amount) AS total_loan,
       RANK() OVER(ORDER BY SUM(loan_amount) DESC) AS state_rank
FROM loans_data
GROUP BY state;

-- Income Verification Analysis --
SELECT verified_income,
       COUNT(*) AS total_customers,
       ROUND(AVG(loan_amount),2) AS avg_loan_amount
FROM loans_data
GROUP BY verified_income;