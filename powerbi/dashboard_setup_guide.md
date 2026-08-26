# Retail Sales Data Operations — Power BI Setup & Building Guide

## 1. Overview
This setup guide provides step-by-step instructions for assembling the **Retail Sales Data Operations Dashboard** in Power BI Desktop using `data/processed/cleaned_data.csv`.

---

## 2. Power BI Architecture Concepts

### A. Power Query (M) vs. DAX
* **Power Query (ETL)**: Used during initial ingestion for data cleaning, column type conversions, trimming whitespace, and filtering before loading data into memory.
* **DAX (Data Analysis Expressions)**: Used post-load for dynamic calculations, measure aggregations, ratios, and time-intelligence logic evaluated on visual render.

### B. Calculated Column vs. DAX Measure
* **Calculated Column**: Evaluated row-by-row during data refresh and stored statically in RAM. Used for slicers or categorizations (e.g., `Profit_Margin`, `Delivery_Days`).
* **DAX Measure**: Calculated dynamically on demand based on user visual filter context. Uses CPU rather than RAM, ensuring optimal dashboard rendering speed.

---

## 3. Data Import & Model Setup Instructions

1. **Launch Power BI Desktop**.
2. Click **Get Data** $\rightarrow$ Select **Text/CSV** $\rightarrow$ Browse to `data/processed/cleaned_data.csv` $\rightarrow$ Click **Transform Data**.
3. **Verify Data Types in Power Query**:
   * `Sales`, `Profit`, `Discount`, `Profit_Margin`, `Unit_Price` $\rightarrow$ **Fixed Decimal Number** / **Decimal Number**
   * `Quantity`, `Delivery_Days`, `DQ_Issue_Count`, `Order_Year` $\rightarrow$ **Whole Number**
   * `Order Date`, `Ship Date`, `Sales Date` $\rightarrow$ **Date**
   * `Customer ID`, `Order ID`, `Product ID`, `Category of Goods`, `Region`, `State`, `DQ_Status` $\rightarrow$ **Text**
4. Click **Close & Apply**.

---

## 4. DAX Measures Creation

In Power BI, click **New Measure** on the Home tab and paste the measures ONE BY ONE from `powerbi/dax_measures.dax`:

1. `Total Sales = SUM(cleaned_data[Sales])`
2. `Total Profit = SUM(cleaned_data[Profit])`
3. `Total Orders = DISTINCTCOUNT(cleaned_data[Order ID])`
4. `Total Quantity = SUM(cleaned_data[Quantity])`
5. `Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)`
6. `Clean Orders = CALCULATE([Total Orders], cleaned_data[DQ_Status] = "PASS")`
7. `Flagged Orders = CALCULATE([Total Orders], cleaned_data[DQ_Status] = "FLAGGED")`
8. `Data Quality Pass Rate % = DIVIDE([Clean Orders], [Total Orders], 0)`

---

## 5. Visual Dashboard Assembly Layout

### Canvas Layout (16:9 Aspect Ratio, Dark Navy Accent Theme)

```
+-----------------------------------------------------------------------------------+
|                     RETAIL SALES DATA OPERATIONS DASHBOARD                        |
+-----------------------------------------------------------------------------------+
| [KPI 1: Sales]  | [KPI 2: Profit] | [KPI 3: Orders] | [KPI 4: Margin%] | [KPI 5: DQ Rate%] |
+-----------------------------------------------------------------------------------+
|  VISUAL 1: Monthly Sales & Profit Trend     |  VISUAL 2: Revenue by Category     |
|  (Line & Clustered Column Chart)            |  (Horizontal Bar Chart)            |
+---------------------------------------------+-------------------------------------+
|  VISUAL 3: Regional Sales & Store Type      |  VISUAL 4: Top 10 Sub-Categories    |
|  (Stacked Column Chart)                     |  (Profit Margin Leaderboard)        |
+---------------------------------------------+-------------------------------------+
|  SLICERS: [Year]  |  [Region]  |  [Category]  |  [Outlet Type]  |  [DQ Status]    |
+-----------------------------------------------------------------------------------+
```

### Visual Field Drag-and-Drop Specifications

| Visual # | Visual Type | X-Axis / Category | Y-Axis / Values | Legend / Details | Filters |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Card 1** | Card | — | `[Total Sales]` | — | Format: Currency (`₹`) |
| **Card 2** | Card | — | `[Total Profit]` | — | Format: Currency (`₹`) |
| **Card 3** | Card | — | `[Total Orders]` | — | Format: Whole Number |
| **Card 4** | Card | — | `[Profit Margin %]`| — | Format: Percentage (`0.00%`) |
| **Card 5** | Card | — | `[Data Quality Pass Rate %]`| — | Format: Percentage (`0.00%`) |
| **Visual 1**| Line & Clustered Column | `Order_Month` | Bar: `[Total Sales]`, Line: `[Total Profit]` | — | Sort by Month ASC |
| **Visual 2**| Horizontal Bar Chart | `Category of Goods` | `[Total Sales]` | — | Sort by Sales DESC |
| **Visual 3**| Stacked Column Chart | `Region` | `[Total Sales]` | `Outlet Type` | Stack by Small/Med/Large |
| **Visual 4**| Horizontal Bar Chart | `Sub-Category` | `[Profit Margin %]`| — | Top 10 Filter applied |
| **Slicers** | Slicer Controls | `Order_Year`, `Region`, `Category of Goods`, `Outlet Type`, `DQ_Status` | — | Dropdown / Tile |
