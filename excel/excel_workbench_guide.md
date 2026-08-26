# Retail Sales Data Operations — Excel Workbench Guide

## 1. Overview
The Excel workbench (`excel/Retail_Sales_Data_Workbench.xlsx`) serves as an operational reporting suite designed to demonstrate data manipulation, audit metrics, formula construction, and executive dashboarding for retail data operations.

---

## 2. Workbook Structure & Sheet Architecture

| Sheet Name | Purpose | Key Content & Formulas |
| :--- | :--- | :--- |
| **`Dashboard`** | Executive Overview | 8 KPI Cards (Sales, Profit, Orders, Margin, DQ Pass Rate, Exception Count) + Monthly Trend Table |
| **`Analysis`** | Category Aggregations | Summary aggregation table using `=COUNTIF()`, `=SUMIF()`, and formula margin ratios `=D4/C4` |
| **`Data_Quality`** | Quality Audit Summary | Rule violation counts and percentage pass rates |
| **`Exceptions`** | Operational Log | Sample 1,000 flagged exception records for operational investigation |
| **`Clean_Data`** | Processed Master | Sample 5,000 clean records with numeric types & calculated metrics (`Profit_Margin`, `Delivery_Days`, `Unit_Price`) |

---

## 3. Core Excel Formulas Demonstrated

### A. SUMIFS & COUNTIFS Aggregations
* **Total Sales by Category**:
  ```excel
  =SUMIF(Clean_Data!I2:I5001, "Furniture", Clean_Data!E2:E5001)
  ```
* **Order Count by Region and Outlet Type**:
  ```excel
  =COUNTIFS(Clean_Data!J2:J5001, "East", Clean_Data!G2:G5001, "Large")
  ```

### B. XLOOKUP / VLOOKUP Data Retrieval
* **Fetch Customer Name by Order ID**:
  ```excel
  =XLOOKUP(A2, Clean_Data!O2:O5001, Clean_Data!B2:B5001, "Not Found")
  ```
  *(Alternative VLOOKUP equivalent)*:
  ```excel
  =VLOOKUP(A2, Clean_Data!A2:Y5001, 2, FALSE)
  ```

### C. Logic & Quality Flagging (IF / AND / OR)
* **Flag High Discount Risk**:
  ```excel
  =IF(AND(Clean_Data!X2>0.30, Clean_Data!Z2<0.10), "HIGH DISCOUNT RISK", "NORMAL")
  ```

---

## 4. Step-by-Step Instructions to Build Pivot Tables & Charts

1. **Select Master Range**: Go to `Clean_Data` sheet, press `Ctrl + A` (or select range `A3:AD5003`).
2. **Insert Pivot Table**: Click **Insert** tab $\rightarrow$ **PivotTable** $\rightarrow$ Choose **New Worksheet** $\rightarrow$ Click **OK**.
3. **Configure Pivot Fields**:
   * Drag **`Category of Goods`** into **Rows**.
   * Drag **`Region`** into **Columns**.
   * Drag **`Sales`** into **Values** (Summarize value by `Sum` $\rightarrow$ Format Number as Currency `₹`).
   * Drag **`Profit`** into **Values** (Summarize value by `Sum` $\rightarrow$ Format Number as Currency `₹`).
4. **Insert Pivot Chart**:
   * Click anywhere inside the Pivot Table.
   * Go to **PivotTable Analyze** tab $\rightarrow$ Click **PivotChart**.
   * Select **Clustered Column Chart** $\rightarrow$ Click **OK**.
   * Apply Theme Colors (Navy / Gold) and Title: *"Sales & Profitability by Category & Region"*.
