
-- ==========================================
-- ONLINE RETAIL DATA ANALYSIS
-- Database: online_retail_analysis
-- ==========================================

USE online_retail_analysis;


-- 1. OVERALL BUSINESS PERFORMANCE

SELECT
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    COUNT(DISTINCT CustomerID) AS Total_Customers,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail;


-- 2. COUNTRY-WISE REVENUE

SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail
GROUP BY Country
ORDER BY Total_Revenue DESC;


-- 3. TOP 10 COUNTRIES BY REVENUE

SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail
GROUP BY Country
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 4. MONTH + YEAR-WISE SALES TREND

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail
GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate)
ORDER BY Sales_Year, Sales_Month;


-- 5. YEAR-WISE REVENUE

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    SUM(Quantity) AS Total_Quantity
FROM online_retail
GROUP BY YEAR(InvoiceDate)
ORDER BY Total_Revenue DESC;


-- 6. TOP 10 CUSTOMERS BY SPENDING

SELECT
    CustomerID,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Revenue), 2) AS Total_Spending
FROM online_retail
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Spending DESC
LIMIT 10;


-- 7. COUNTRY-WISE CUSTOMER COUNT

SELECT
    Country,
    COUNT(DISTINCT CustomerID) AS Total_Customers
FROM online_retail
WHERE CustomerID IS NOT NULL
GROUP BY Country
ORDER BY Total_Customers DESC;


-- 8. TOP 10 BEST-SELLING PRODUCTS

SELECT
    StockCode,
    Description,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail
GROUP BY StockCode, Description
ORDER BY Total_Quantity_Sold DESC
LIMIT 10;


-- 9. TOP 10 PRODUCTS BY REVENUE

SELECT
    StockCode,
    Description,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM online_retail
GROUP BY StockCode, Description
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 10. ZERO-REVENUE PRODUCTS

SELECT
    StockCode,
    Description,
    SUM(Quantity) AS Total_Quantity,
    SUM(Revenue) AS Total_Revenue
FROM online_retail
GROUP BY StockCode, Description
HAVING SUM(Revenue) = 0
ORDER BY Total_Quantity DESC;


-- 11. AVERAGE ORDER VALUE (AOV)

SELECT
    COUNT(DISTINCT InvoiceNo) AS Total_Orders,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(
        SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Order_Value
FROM online_retail;
