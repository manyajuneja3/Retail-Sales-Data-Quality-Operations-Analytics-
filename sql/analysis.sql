-- ============================================================================
-- RETAIL SALES DATA OPERATIONS — SQL ANALYTICAL SUITE
-- File: sql/analysis.sql
-- Compatible with: SQLite, PostgreSQL, MySQL, Snowflake, BigQuery
-- Description: Interview-ready SQL queries covering Executive KPIs, Category
--              performance, Regional analytics, Shipping metrics, and Data Quality audits.
-- ============================================================================


-- ----------------------------------------------------------------------------
-- QUERY 1: Overall Executive Business KPIs
-- Evaluates total sales, gross profit, units sold, total order volume, and profit margin.
-- ----------------------------------------------------------------------------
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales_INR,
    ROUND(SUM(Profit), 2) AS Total_Profit_INR,
    SUM(Quantity) AS Total_Quantity_Sold,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Overall_Profit_Margin_Percent
FROM cleaned_data;


-- ----------------------------------------------------------------------------
-- QUERY 2: Revenue and Profitability by Category of Goods
-- Aggregates sales performance across retail product categories.
-- ----------------------------------------------------------------------------
SELECT
    `Category of Goods` AS Product_Category,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Sales), 2) AS Category_Sales_INR,
    ROUND(SUM(Profit), 2) AS Category_Profit_INR,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Percent
FROM cleaned_data
GROUP BY `Category of Goods`
ORDER BY Category_Sales_INR DESC;


-- ----------------------------------------------------------------------------
-- QUERY 3: Sales Performance by Geographic Region & State
-- Ranks performance across 4 regions and 10 state territories.
-- ----------------------------------------------------------------------------
SELECT
    Region,
    State,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Regional_Sales_INR,
    ROUND(SUM(Profit), 2) AS Regional_Profit_INR,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Percent
FROM cleaned_data
GROUP BY Region, State
ORDER BY Region ASC, Regional_Sales_INR DESC;


-- ----------------------------------------------------------------------------
-- QUERY 4: Sales Distribution by Outlet Type & City Classification
-- Evaluates market performance across store sizes (Small, Medium, Large) and Tier 1 / Tier 2 / Village.
-- ----------------------------------------------------------------------------
SELECT
    `Outlet Type`,
    `City Type`,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales_INR,
    ROUND(SUM(Profit), 2) AS Total_Profit_INR,
    ROUND(AVG(Sales), 2) AS Avg_Order_Value_INR
FROM cleaned_data
GROUP BY `Outlet Type`, `City Type`
ORDER BY `Outlet Type`, Total_Sales_INR DESC;


-- ----------------------------------------------------------------------------
-- QUERY 5: Customer Segment Performance
-- Compares Consumer vs Corporate purchasing volume and profit contribution.
-- ----------------------------------------------------------------------------
SELECT
    Segment,
    COUNT(DISTINCT `Customer ID`) AS Unique_Customers,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Segment_Sales_INR,
    ROUND(SUM(Profit), 2) AS Segment_Profit_INR,
    ROUND(AVG(Discount) * 100, 2) AS Avg_Discount_Percent
FROM cleaned_data
GROUP BY Segment
ORDER BY Segment_Sales_INR DESC;


-- ----------------------------------------------------------------------------
-- QUERY 6: Monthly Sales & Profitability Trend Analysis
-- Tracks revenue momentum, profit growth, and monthly volume.
-- ----------------------------------------------------------------------------
SELECT
    Order_Month,
    COUNT(DISTINCT `Order ID`) AS Monthly_Orders,
    ROUND(SUM(Sales), 2) AS Monthly_Sales_INR,
    ROUND(SUM(Profit), 2) AS Monthly_Profit_INR,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Monthly_Profit_Margin_Percent
FROM cleaned_data
GROUP BY Order_Month
ORDER BY Order_Month ASC;


-- ----------------------------------------------------------------------------
-- QUERY 7: Top 10 Products by Revenue & Profitability
-- Identifies top SKU drivers in the product portfolio.
-- ----------------------------------------------------------------------------
SELECT
    `Product ID`,
    `Product Name`,
    `Sub-Category`,
    `Category of Goods`,
    SUM(Quantity) AS Total_Units_Sold,
    ROUND(SUM(Sales), 2) AS Total_Revenue_INR,
    ROUND(SUM(Profit), 2) AS Total_Profit_INR
FROM cleaned_data
GROUP BY `Product ID`, `Product Name`, `Sub-Category`, `Category of Goods`
ORDER BY Total_Revenue_INR DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 8: Low-Profit Margin Products with High Revenue (Discount Risk Audit)
-- Flags products generating over ₹50,000 revenue but yielding < 10% profit margin.
-- ----------------------------------------------------------------------------
SELECT
    `Product Name`,
    `Category of Goods`,
    ROUND(SUM(Sales), 2) AS Total_Sales_INR,
    ROUND(SUM(Profit), 2) AS Total_Profit_INR,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Percent
FROM cleaned_data
GROUP BY `Product Name`, `Category of Goods`
HAVING SUM(Sales) > 50000 AND (SUM(Profit) / SUM(Sales)) < 0.10
ORDER BY Profit_Margin_Percent ASC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 9: Discount Tier vs. Profit Margin Impact
-- Categorizes orders into discount bands to evaluate margin erosion.
-- ----------------------------------------------------------------------------
SELECT
    CASE
        WHEN Discount = 0 THEN '0% (No Discount)'
        WHEN Discount > 0 AND Discount <= 0.15 THEN '1% - 15% (Low Discount)'
        WHEN Discount > 0.15 AND Discount <= 0.30 THEN '16% - 30% (Medium Discount)'
        ELSE '31% - 50% (High Discount)'
    END AS Discount_Band,
    COUNT(DISTINCT `Order ID`) AS Order_Count,
    ROUND(SUM(Sales), 2) AS Total_Sales_INR,
    ROUND(SUM(Profit), 2) AS Total_Profit_INR,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Effective_Profit_Margin_Percent
FROM cleaned_data
GROUP BY
    CASE
        WHEN Discount = 0 THEN '0% (No Discount)'
        WHEN Discount > 0 AND Discount <= 0.15 THEN '1% - 15% (Low Discount)'
        WHEN Discount > 0.15 AND Discount <= 0.30 THEN '16% - 30% (Medium Discount)'
        ELSE '31% - 50% (High Discount)'
    END
ORDER BY Total_Sales_INR DESC;


-- ----------------------------------------------------------------------------
-- QUERY 10: Shipping Performance & Delivery Days by Ship Mode
-- Analyzes operational dispatch speed across logistics options.
-- ----------------------------------------------------------------------------
SELECT
    `Ship Mode`,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(AVG(Delivery_Days), 2) AS Avg_Delivery_Days,
    MIN(Delivery_Days) AS Min_Delivery_Days,
    MAX(Delivery_Days) AS Max_Delivery_Days
FROM cleaned_data
GROUP BY `Ship Mode`
ORDER BY Avg_Delivery_Days ASC;


-- ----------------------------------------------------------------------------
-- QUERY 11: Data Quality Audit Summary
-- Measures operational data health: Clean vs Flagged order count & Pass Rate %.
-- ----------------------------------------------------------------------------
SELECT
    COUNT(*) AS Total_Processed_Orders,
    SUM(CASE WHEN DQ_Status = 'PASS' THEN 1 ELSE 0 END) AS Clean_Orders,
    SUM(CASE WHEN DQ_Status = 'FLAGGED' THEN 1 ELSE 0 END) AS Flagged_Orders,
    ROUND(
        (SUM(CASE WHEN DQ_Status = 'PASS' THEN 1.0 ELSE 0 END) / COUNT(*)) * 100,
        2
    ) AS Data_Quality_Pass_Rate_Percent
FROM cleaned_data;


-- ----------------------------------------------------------------------------
-- QUERY 12: Data Quality Rule Violation Frequency Breakdown
-- Audits specific rule failure counts across the dataset.
-- ----------------------------------------------------------------------------
SELECT
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_YEAR_MISMATCH%' THEN 1 ELSE 0 END) AS Year_Mismatch_Count,
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_SALES_DATE_TIMING%' THEN 1 ELSE 0 END) AS Sales_Date_Timing_Anomaly_Count,
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_SHIP_DATE_TIMING%' THEN 1 ELSE 0 END) AS Ship_Date_Timing_Anomaly_Count,
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_NUMERIC_OUTOFBOUNDS%' THEN 1 ELSE 0 END) AS Numeric_Out_of_Bounds_Count,
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_POSTAL_CODE_INVALID%' THEN 1 ELSE 0 END) AS Postal_Code_Invalid_Count,
    SUM(CASE WHEN DQ_Issue_Types LIKE '%DQ_DUPLICATE_ORDER_ID%' THEN 1 ELSE 0 END) AS Duplicate_Order_ID_Count
FROM cleaned_data;


-- ----------------------------------------------------------------------------
-- QUERY 13: Order ID Integrity & Duplicate Audit
-- Verifies primary key uniqueness across orders.
-- ----------------------------------------------------------------------------
SELECT
    `Order ID`,
    COUNT(*) AS Occurrence_Count
FROM cleaned_data
GROUP BY `Order ID`
HAVING COUNT(*) > 1;


-- ----------------------------------------------------------------------------
-- QUERY 14: Sub-Category to Category Hierarchy Consistency Audit
-- Audits whether any Sub-Category is mapped to multiple parent categories.
-- ----------------------------------------------------------------------------
SELECT
    `Sub-Category`,
    COUNT(DISTINCT `Category of Goods`) AS Mapped_Category_Count
FROM cleaned_data
GROUP BY `Sub-Category`
HAVING COUNT(DISTINCT `Category of Goods`) > 1;


-- ----------------------------------------------------------------------------
-- QUERY 15: State to Region Geographic Integrity Audit
-- Audits whether any State is assigned to multiple regions.
-- ----------------------------------------------------------------------------
SELECT
    State,
    COUNT(DISTINCT Region) AS Mapped_Region_Count
FROM cleaned_data
GROUP BY State
HAVING COUNT(DISTINCT Region) > 1;
