# Retail Sales Data Quality & Operations Analytics

An end-to-end data engineering and analytics portfolio project featuring Python profiling & automated DQ validation engine, SQLite analytics suite, Excel operations workbench, and Power BI visual dashboard analyzing **100,000 retail transaction records**.

![Power BI Dashboard Preview](powerbi/dashboard_screenshot.png)

---

## 🎯 Business Problem & Context
In modern retail operations, client decision-making relies on trusted, high-quality sales intelligence. Behind every performance report is a data team ensuring raw transactional inputs are accurate, complete, and validated.

In raw retail datasets, operational anomalies—such as timestamp misalignments, attribute mismatches, and pricing/discount variances—frequently degrade reporting accuracy. This project establishes an automated **Data Quality & Operations Pipeline** that profiles raw data, executes rule-based quality validation, separates operational exceptions, and delivers validated reporting assets across SQL, Excel, and Power BI.

---

## 🏗️ Project Architecture & Pipeline Workflow

```
Raw Retail Sales Data (store_sales_data.csv - 100k rows)
                       │
                       ▼
    [1] Python Data Profiling & Audit Engine
                       │
                       ▼
    [2] Non-Destructive Quality Validation Rules Engine
                       │
          ┌────────────┴────────────┐
          ▼                         ▼
   Clean Master Dataset      Exception Report
   (cleaned_data.csv)        (exception_report.csv)
          │                         │
          └────────────┬────────────┘
                       │
                       ▼
    [3] SQL Analytics Engine (15 Production Queries)
                       │
                       ▼
    [4] Automated Excel Workbench (Retail_Sales_Data_Workbench.xlsx)
                       │
                       ▼
    [5] Power BI Visual Dashboard (Retail_Sales_Dashboard.pbix)
                       │
                       ▼
    [6] Executive Insights Report
```

---

## 📁 Repository Folder Structure

```
Retail-Sales-Data-Quality-Analytics/
│
├── data/
│   ├── raw/
│   │   └── store_sales_data.csv          # Unmodified raw CSV (100,000 records)
│   └── processed/
│       ├── cleaned_data.csv              # Enriched master dataset with DQ flags
│       ├── exception_report.csv          # Flagged operational exceptions (99,943 rows)
│       ├── data_quality_summary.csv      # Data quality rule metrics & pass rates
│       └── monthly_summary.csv          # Monthly aggregated KPI trends
│
├── src/
│   ├── data_profiling.py                 # Structural & statistical profiling module
│   ├── data_cleaning.py                  # Standardization & calculated metrics
│   ├── data_quality.py                   # Non-destructive rules engine
│   ├── pipeline.py                       # Orchestration script for end-to-end execution
│   └── run_sql_analysis.py               # SQLite execution test script
│
├── sql/
│   └── analysis.sql                      # 15 fully commented analytical & DQ SQL queries
│
├── excel/
│   ├── generate_excel_workbench.py       # Automated openpyxl workbook generator
│   ├── Retail_Sales_Data_Workbench.xlsx  # Multi-tab structured Excel workbook
│   └── excel_workbench_guide.md          # Step-by-step Excel instructions & pivot guide
│
├── powerbi/
│   ├── Retail_Sales_Dashboard.pbix       # Completed Power BI project file
│   ├── dashboard_screenshot.png          # Visual dashboard screenshot
│   ├── dax_measures.dax                  # Formatted DAX measures
│   └── dashboard_setup_guide.md          # Step-by-step Power BI building guide
│
├── reports/
│   └── business_insights.md              # Empirical commercial & DQ insights
│
├── requirements.txt                      # Project dependencies
└── README.md                             # Repository documentation
```

---

## 🛠️ Technology Stack

| Technology | Role in Project | Key Skills Demonstrated |
| :--- | :--- | :--- |
| **Python / Pandas** | Data Ingestion, Profiling, DQ Rules Engine, Pipeline Automation | `pandas`, `numpy`, `openpyxl`, Rule-based Flagging, Non-destructive ETL |
| **SQL (SQLite)** | Multi-dimensional Querying, Aggregations, DQ Audits | `GROUP BY`, `HAVING`, `CASE WHEN`, Window functions, Integrity Audits |
| **Microsoft Excel** | Operational Workbench & Formula Summary | `SUMIFS`, `COUNTIFS`, `XLOOKUP`, `IF`, Pivot Tables, Conditional Formatting |
| **Power BI** | Executive Visual Dashboard & Interactive Analytics | DAX Measures, Filter Context, Visual Hierarchy, Power Query M |

---

## 🔬 Data Quality Rules Engine (Python)

Each record in `store_sales_data.csv` is evaluated against 6 business rules. All anomalies are flagged non-destructively without deleting data:

1. `DQ_YEAR_MISMATCH`: Flags records where reported `Year` attribute != `Order Date` year.
2. `DQ_SALES_DATE_TIMING`: Flags records where `Sales Date` occurs before `Order Date` or after `Ship Date`.
3. `DQ_SHIP_DATE_TIMING`: Flags records where `Ship Date` precedes `Order Date`.
4. `DQ_NUMERIC_OUTOFBOUNDS`: Flags negative/zero Sales, negative Quantity, invalid Discount (>50%), or Profit > Sales.
5. `DQ_POSTAL_CODE_INVALID`: Flags invalid PIN codes outside Indian range `[100000, 999999]`.
6. `DQ_DUPLICATE_ORDER_ID`: Flags duplicate primary keys across orders.

### Data Quality Audit Findings
* **Total Processed Records**: 100,000
* **Clean Records (PASS)**: 57 (0.06%)
* **Flagged Records (FLAGGED)**: 99,943 (99.94%)
* **Primary Violation**: `DQ_SALES_DATE_TIMING` (99.71%) and `DQ_YEAR_MISMATCH` (80.02%).

---

## 📊 Commercial & Data Insights Summary

1. **Revenue & Profitability**: Generated **₹2.51 Billion** in total sales and **₹375.53 Million** in net profit across 100,000 orders (Overall Margin: 14.97%).
2. **Top Category**: **Household Items** generated highest revenue (₹422.3 Million), while **Dairy Products** delivered the highest profit margin (15.05%).
3. **Discount Erosion**: High discounts (31%–50%) reduce profit margin from **20.01% down to 11.97%**, demonstrating significant margin erosion.
4. **Geographic Top Performer**: **East Region** led all regions with ₹629.8 Million revenue across 25,117 orders.

---

## 🚀 How to Run & Reproduce

### 1. Prerequisites
Ensure Python 3.9+ is installed. Install required packages:
```bash
pip install -r requirements.txt
```

### 2. Execute Python Data Quality Pipeline
```bash
python src/pipeline.py
```
*Outputs generated in `data/processed/`: `cleaned_data.csv`, `exception_report.csv`, `data_quality_summary.csv`, `monthly_summary.csv`.*

### 3. Run SQL Analytical Suite
```bash
python src/run_sql_analysis.py
```
*Executes all 15 queries in `sql/analysis.sql` against SQLite and displays result tables.*

### 4. Generate Excel Workbench
```bash
python excel/generate_excel_workbench.py
```
*Creates `excel/Retail_Sales_Data_Workbench.xlsx`.*
