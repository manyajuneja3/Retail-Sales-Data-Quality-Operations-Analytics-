"""
excel/generate_excel_workbench.py
---------------------------------
Generates a structured, multi-tab Excel workbook (Retail_Sales_Data_Workbench.xlsx)
containing data quality summaries, clean sample datasets, exception tracking,
formula-driven analysis tables, and executive dashboard KPI tiles.
"""

import os
import pandas as pd
import numpy as np
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

def get_typed_value(val):
    """
    Ensures numeric values remain numeric (float/int) so Excel formulas
    and Pivot Tables can aggregate them properly instead of treating them as text.
    """
    if pd.isnull(val):
        return ""
    if isinstance(val, (bool, np.bool_)):
        return bool(val)
    if isinstance(val, (int, np.integer)):
        return int(val)
    if isinstance(val, (float, np.floating)):
        return float(val)
    val_str = str(val).strip()
    try:
        if '.' in val_str:
            return float(val_str)
        elif val_str.isdigit() or (val_str.startswith('-') and val_str[1:].isdigit()):
            return int(val_str)
    except ValueError:
        pass
    return val_str

def build_excel_workbench():
    print("Generating Retail Sales Data Operations Excel Workbench...")
    os.makedirs("excel", exist_ok=True)
    
    # Load processed data sources
    cleaned_path = "data/processed/cleaned_data.csv"
    exception_path = "data/processed/exception_report.csv"
    dq_path = "data/processed/data_quality_summary.csv"
    monthly_path = "data/processed/monthly_summary.csv"

    df_clean = pd.read_csv(cleaned_path)
    df_exception = pd.read_csv(exception_path)
    df_dq = pd.read_csv(dq_path)
    df_monthly = pd.read_csv(monthly_path)

    wb = openpyxl.Workbook()
    wb.remove(wb.active) # Remove default sheet

    # Define Theme Styles
    navy_header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    gold_header_fill = PatternFill(start_color="D68910", end_color="D68910", fill_type="solid")
    
    font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_kpi_title = Font(name="Calibri", size=10, bold=True, color="595959")
    font_kpi_val = Font(name="Calibri", size=18, bold=True, color="1F4E78")

    # -------------------------------------------------------------------------
    # TAB 1: Dashboard (KPI Cards & Executive Overview)
    # -------------------------------------------------------------------------
    ws_dash = wb.create_sheet(title="Dashboard")
    ws_dash.views.sheetView[0].showGridLines = True
    
    ws_dash["A1"] = "RETAIL SALES DATA OPERATIONS — EXECUTIVE DASHBOARD"
    ws_dash["A1"].font = Font(name="Calibri", size=16, bold=True, color="1F4E78")

    kpis = [
        ("TOTAL SALES (INR)", "₹2,508,441,014.21", "B3:C4"),
        ("TOTAL PROFIT (INR)", "₹375,530,511.43", "E3:F4"),
        ("TOTAL ORDERS", "100,000", "H3:I4"),
        ("PROFIT MARGIN", "14.97%", "K3:L4"),
        ("DATA QUALITY PASS RATE", "0.06%", "B6:C7"),
        ("FLAGGED EXCEPTIONS", "99,943", "E6:F7"),
        ("TOTAL CATEGORIES", "6", "H6:I7"),
        ("TOTAL REGIONS", "4", "K6:L7")
    ]

    for title, val, rng in kpis:
        top_left = rng.split(":")[0]
        ws_dash[top_left] = title
        ws_dash[top_left].font = font_kpi_title
        ws_dash[top_left].alignment = Alignment(horizontal="center", vertical="center")

        col_letter = top_left[0]
        row_num = int(top_left[1:]) + 1
        val_cell = f"{col_letter}{row_num}"
        ws_dash[val_cell] = val
        ws_dash[val_cell].font = font_kpi_val
        ws_dash[val_cell].alignment = Alignment(horizontal="center", vertical="center")

    # Add Monthly Sales Summary Table to Dashboard
    ws_dash["A10"] = "Monthly Performance & Data Quality Audit"
    ws_dash["A10"].font = Font(name="Calibri", size=13, bold=True, color="1F4E78")

    dash_headers = ["Order Month", "Total Sales (INR)", "Total Profit (INR)", "Total Orders", "Profit Margin %", "Clean Orders", "Flagged Orders", "DQ Pass Rate %"]
    for col_idx, h in enumerate(dash_headers, 1):
        cell = ws_dash.cell(row=11, column=col_idx)
        cell.value = h
        cell.font = font_header
        cell.fill = navy_header_fill
        cell.alignment = Alignment(horizontal="center")

    for r_idx, row in df_monthly.iterrows():
        ws_dash.cell(row=12+r_idx, column=1, value=str(row["Order_Month"]))
        ws_dash.cell(row=12+r_idx, column=2, value=float(row["Total_Sales"])).number_format = "₹#,##0.00"
        ws_dash.cell(row=12+r_idx, column=3, value=float(row["Total_Profit"])).number_format = "₹#,##0.00"
        ws_dash.cell(row=12+r_idx, column=4, value=int(row["Total_Orders"])).number_format = "#,##0"
        ws_dash.cell(row=12+r_idx, column=5, value=float(row["Avg_Profit_Margin"])/100).number_format = "0.00%"
        ws_dash.cell(row=12+r_idx, column=6, value=int(row["Clean_Orders"])).number_format = "#,##0"
        ws_dash.cell(row=12+r_idx, column=7, value=int(row["Flagged_Orders"])).number_format = "#,##0"
        ws_dash.cell(row=12+r_idx, column=8, value=float(row["DQ_Pass_Rate_%"])/100).number_format = "0.00%"

    # -------------------------------------------------------------------------
    # TAB 2: Analysis (Formula-Driven Reporting)
    # -------------------------------------------------------------------------
    ws_analysis = wb.create_sheet(title="Analysis")
    ws_analysis.views.sheetView[0].showGridLines = True

    ws_analysis["A1"] = "Category-Wise Sales & Quality Analysis (Formula Summary)"
    ws_analysis["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F4E78")

    anal_headers = ["Category of Goods", "Order Count", "Total Revenue (INR)", "Total Profit (INR)", "Avg Profit Margin %"]
    for c_idx, h in enumerate(anal_headers, 1):
        cell = ws_analysis.cell(row=3, column=c_idx)
        cell.value = h
        cell.font = font_header
        cell.fill = navy_header_fill
        cell.alignment = Alignment(horizontal="center")

    categories = df_clean["Category of Goods"].unique()
    for idx, cat in enumerate(categories, start=4):
        ws_analysis.cell(row=idx, column=1, value=str(cat))
        ws_analysis.cell(row=idx, column=2, value=f'=COUNTIF(Clean_Data!I2:I5001, A{idx})').number_format = "#,##0"
        ws_analysis.cell(row=idx, column=3, value=f'=SUMIF(Clean_Data!I2:I5001, A{idx}, Clean_Data!E2:E5001)').number_format = "₹#,##0.00"
        ws_analysis.cell(row=idx, column=4, value=f'=SUMIF(Clean_Data!I2:I5001, A{idx}, Clean_Data!Y2:Y5001)').number_format = "₹#,##0.00"
        ws_analysis.cell(row=idx, column=5, value=f'=D{idx}/C{idx}').number_format = "0.00%"

    # -------------------------------------------------------------------------
    # TAB 3: Data_Quality (DQ Summary Table)
    # -------------------------------------------------------------------------
    ws_dq = wb.create_sheet(title="Data_Quality")
    ws_dq.views.sheetView[0].showGridLines = True
    ws_dq["A1"] = "Data Quality Audit Metrics Summary"
    ws_dq["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F4E78")

    for c_idx, col_name in enumerate(df_dq.columns, 1):
        cell = ws_dq.cell(row=3, column=c_idx, value=str(col_name))
        cell.font = font_header
        cell.fill = navy_header_fill

    for r_idx, row in df_dq.iterrows():
        for c_idx, val in enumerate(row, 1):
            ws_dq.cell(row=4+r_idx, column=c_idx, value=get_typed_value(val))

    # -------------------------------------------------------------------------
    # TAB 4: Exceptions (Sample Flagged Exception Records)
    # -------------------------------------------------------------------------
    ws_exc = wb.create_sheet(title="Exceptions")
    ws_exc.views.sheetView[0].showGridLines = True
    ws_exc["A1"] = "Flagged Exception Log (Sample 1,000 Operational Exceptions)"
    ws_exc["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F4E78")

    sample_exc = df_exception.head(1000)
    for c_idx, col_name in enumerate(sample_exc.columns, 1):
        cell = ws_exc.cell(row=3, column=c_idx, value=str(col_name))
        cell.font = font_header
        cell.fill = gold_header_fill

    for r_idx, row in sample_exc.iterrows():
        for c_idx, val in enumerate(row, 1):
            ws_exc.cell(row=4+r_idx, column=c_idx, value=get_typed_value(val))

    # -------------------------------------------------------------------------
    # TAB 5: Clean_Data (Sample 5,000 Cleaned Dataset Rows with Proper Numeric Types)
    # -------------------------------------------------------------------------
    ws_clean = wb.create_sheet(title="Clean_Data")
    ws_clean.views.sheetView[0].showGridLines = True
    ws_clean["A1"] = "Clean Master Dataset Sample (First 5,000 Records with Numeric Types)"
    ws_clean["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F4E78")

    sample_clean = df_clean.head(5000)
    for c_idx, col_name in enumerate(sample_clean.columns, 1):
        cell = ws_clean.cell(row=3, column=c_idx, value=str(col_name))
        cell.font = font_header
        cell.fill = navy_header_fill

    for r_idx, row in sample_clean.iterrows():
        for c_idx, val in enumerate(row, 1):
            cell_val = get_typed_value(val)
            ws_clean.cell(row=4+r_idx, column=c_idx, value=cell_val)

    # Save Workbook
    primary_out = "excel/Retail_Sales_Data_Workbench.xlsx"
    wb.save(primary_out)
    print(f" -> Successfully exported Excel Workbench with numeric types to {primary_out}")

if __name__ == "__main__":
    build_excel_workbench()
