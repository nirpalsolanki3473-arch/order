# 📦 Order Delivery Performance & Delay Analysis

### An end-to-end data analytics project to investigate delivery delays, evaluate courier performance, and identify warehouse-level operational patterns.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Excel](https://img.shields.io/badge/Microsoft%20Excel-Reporting-green?logo=microsoftexcel)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 Project Overview

Late deliveries can affect customer satisfaction, operational efficiency, and business performance. Understanding where delays occur and which operational factors are associated with them can help businesses improve their delivery processes.

This project analyzes order delivery performance across multiple warehouses and courier services. It uses Python for data generation and analysis, MySQL for querying, Excel for reporting, and Power BI for interactive visualization.

The objective is to identify delivery delay patterns, compare courier performance, evaluate warehouse operations, and highlight potentially high-risk delivery segments.

> **Dataset note:** This project uses a synthetic dataset generated with Python for analytical practice. It does not represent actual company transactions or real-world delivery performance.

## 🎯 Business Objectives

- Measure overall order delivery performance.
- Calculate the percentage of orders delivered late.
- Compare delivery performance across different courier services.
- Identify warehouses with higher late-delivery rates.
- Analyze monthly delivery trends and seasonal patterns.
- Evaluate dispatch time and transit time.
- Identify delivery segments associated with higher delay rates.
- Present findings through an Excel report and Power BI dashboard.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Dataset generation, data preparation, and analysis |
| Pandas | Data manipulation and aggregation |
| NumPy | Synthetic data generation |
| MySQL 8 | SQL-based analysis and business queries |
| Microsoft Excel | Formula-driven reporting and summaries |
| Power BI | Interactive dashboard and visualization |
| Git & GitHub | Project documentation and version control |

## 📂 Repository Structure

```text
order/
│
├── README.md
│
├── analysis.py
│
├── orders.csv
│
├── queries.sql
│
├── delivery_report.xlsx
│
└── lateorder.pbix
```

| File | Description |
|---|---|
| `analysis.py` | Generates the dataset, performs analysis, and creates the Excel report |
| `orders.csv` | Dataset containing 5,000 order records |
| `queries.sql` | MySQL database creation, table definition, and analytical queries |
| `delivery_report.xlsx` | Excel report containing summary metrics and detailed data |
| `lateorder.pbix` | Power BI dashboard |
| `README.md` | Project documentation |

## 📊 Dataset Description

The dataset contains **5,000 synthetic order records** covering January 1, 2025, to December 31, 2025.

It includes four warehouses and three courier services.

### Dataset dimensions

| Attribute | Details |
|---|---|
| Total records | 5,000 |
| Time period | January–December 2025 |
| Warehouses | Chicago, Dallas, Atlanta, Phoenix |
| Courier services | Courier A, Courier B, Courier C |
| Currency | USD |
| Data type | Synthetic |

### Data Dictionary

| Column | Description |
|---|---|
| `order_id` | Unique identifier for each order |
| `order_date` | Date when the order was placed |
| `warehouse` | Warehouse responsible for the order |
| `courier` | Courier service handling the delivery |
| `order_value_usd` | Order value in USD |
| `promised_days` | Expected delivery time in days |
| `dispatch_days` | Time taken to dispatch an order |
| `transit_days` | Time taken during transportation |
| `delivery_days` | Total delivery time |
| `is_late` | 1 = Late delivery, 0 = On-time delivery |

## 🔄 Project Workflow

### 1. Data Generation & Preparation — Python

Used Python to generate a reproducible synthetic dataset with 5,000 order records.

Key activities:

- Generated order dates, warehouses, couriers, and order values.
- Created dispatch and transit duration fields.
- Calculated total delivery days.
- Created a late-delivery indicator.
- Checked and removed duplicate order IDs.
- Removed missing records.
- Exported the prepared dataset to CSV.

**Late delivery calculation:**

`delivery_days = dispatch_days + transit_days`

`is_late = 1 when delivery_days > promised_days`

The dataset is generated using a fixed random seed, making the results reproducible.

### 2. SQL Analysis — MySQL 8

Imported the CSV dataset into MySQL and performed business-focused analysis.

SQL concepts used:

- `SELECT` and `WHERE`
- Aggregate functions: `COUNT()`, `SUM()`, `AVG()`
- `GROUP BY` and `ORDER BY`
- `ROUND()`
- Date functions: `QUARTER()`
- Window functions: `RANK()`

### Business Questions Answered

1. What is the total number of orders?
2. How many orders were delivered late?
3. What is the overall late-delivery rate?
4. Which courier has the highest late-delivery rate?
5. Which warehouse experiences more delivery delays?
6. How does warehouse performance change across quarters?
7. Which warehouse and courier combinations have the highest number of late orders?

### 3. Excel Reporting

Created an Excel report using Python and OpenPyXL.

The report includes:

- Summary of total order value.
- Overall late-delivery rate.
- Warehouse-level order and delay summaries.
- Courier-level performance summaries.
- Detailed order-level dataset.
- Formula-driven calculations.

### 4. Power BI Dashboard

Created an interactive Power BI dashboard to communicate delivery performance and operational trends.

**Dashboard Preview**

![Order Delivery Performance Dashboard](https://raw.githubusercontent.com/nirpalsolanki3473-arch/order/main/Screenshot%202026-12-21%20144757.png)

The dashboard is intended to help users explore:

- Overall delivery performance.
- Late versus on-time orders.
- Courier-level comparisons.
- Warehouse-level delivery performance.
- Delivery delay trends.
- Operational patterns across the reporting period.

**Dashboard file:** [`lateorder.pbix`](lateorder.pbix)

## 📈 Key Performance Indicators (KPIs)

The following metrics were calculated from the included dataset.

| KPI | Result |
|---|---:|
| Total Orders | 5,000 |
| Late Orders | 1,106 |
| On-Time Orders | 3,894 |
| Overall Late Rate | 22.12% |
| Total Order Value | $1,280,779 |
| Average Order Value | $256.16 |
| Average Delivery Time | 3.33 days |

### KPI Definitions

**Late Delivery Rate**

`Late Orders / Total Orders × 100`

**On-Time Delivery Rate**

`On-Time Orders / Total Orders × 100`

**Average Delivery Time**

`Total Delivery Days / Total Orders`

## 🔍 Key Findings & Business Insights

### 1. Courier Performance

| Courier | Orders | Late Orders | Late Rate |
|---|---:|---:|---:|
| Courier A | 1,989 | 319 | 16.04% |
| Courier B | 1,781 | 313 | 17.57% |
| Courier C | 1,230 | 474 | 38.54% |

**Insight:** Courier C has the highest late-delivery rate at 38.54%, substantially above Courier A and Courier B.

**Business implication:** Courier C's delivery process should be investigated, particularly its transit performance.

### 2. Warehouse Performance

| Warehouse | Orders | Late Orders | Late Rate |
|---|---:|---:|---:|
| Chicago | 2,043 | 503 | 24.62% |
| Atlanta | 987 | 211 | 21.38% |
| Phoenix | 712 | 153 | 21.49% |
| Dallas | 1,258 | 239 | 19.00% |

**Insight:** Chicago has the highest late-delivery rate at 24.62%, while Dallas has the lowest at 19.00%.

**Business implication:** Chicago's dispatch and delivery operations deserve further investigation.

### 3. Monthly Delivery Trends

| Month | Late Rate |
|---|---:|
| January | 20.71% |
| February | 20.71% |
| March | 17.61% |
| April | 18.57% |
| May | 18.58% |
| June | 19.54% |
| July | 19.67% |
| August | 24.06% |
| September | 16.58% |
| October | 28.87% |
| November | 28.08% |
| December | 31.53% |

**Insight:** December records the highest monthly late-delivery rate at 31.53%. The final quarter also shows elevated delay rates.

**Business implication:** Delivery capacity and dispatch planning during higher-risk periods should be reviewed.

### 4. High-Risk Delivery Segments

A combined risk segment was identified using these conditions:

- Orders handled by Courier C.
- Orders handled by the Chicago warehouse during October–December.

An order meeting either condition was included in this segment.

| Metric | Result |
|---|---:|
| Orders in risk segment | 1,634 |
| Late orders in risk segment | 628 |
| Late-delivery rate | 38.43% |
| Share of all late orders | 56.78% |

**Insight:** This combined segment represents 32.68% of all orders but accounts for 56.78% of late orders.

**Business implication:** These segments are useful priorities for further operational investigation.

> These findings describe patterns deliberately introduced into a synthetic dataset. They should not be interpreted as evidence of real-world business performance or causal relationships.

## 🗄️ How to Run the Project

### Prerequisites

- Python 3.x
- MySQL 8.0
- MySQL Workbench
- Microsoft Excel
- Power BI Desktop

### Step 1: Clone the Repository

```bash
git clone https://github.com/nirpalsolanki3473-arch/order.git
```

```bash
cd order
```

### Step 2: Install Python Libraries

```bash
pip install pandas numpy openpyxl
```

### Step 3: Run Python Analysis

```bash
python analysis.py
```

This script generates:

- `orders.csv`
- `delivery_report.xlsx`

**Note:** Running the script regenerates the synthetic dataset and overwrites the existing output files.

### Step 4: Run SQL Analysis

1. Open MySQL Workbench.
2. Open `queries.sql`.
3. Execute the database and table creation statements.
4. Import `orders.csv` into the `orders` table using the Table Data Import Wizard.
5. Execute the remaining analytical SQL queries.

### Step 5: Open the Excel Report

Open `delivery_report.xlsx` in Microsoft Excel to review the summary and detailed data.

### Step 6: Open the Power BI Dashboard

Open `lateorder.pbix` using Power BI Desktop.

## ⚠️ Limitations

- The dataset is synthetically generated and does not represent real business transactions.
- The warehouse and courier delay patterns are intentionally introduced for practice.
- The analysis is based on one year of generated data.
- The project does not include actual customer feedback, weather conditions, traffic information, or live tracking data.
- The identified patterns cannot establish the real-world causes of delivery delays.

## 🚀 Future Improvements

- Incorporate a real-world logistics dataset.
- Add customer satisfaction and delivery feedback analysis.
- Analyze the impact of order value and delivery distance.
- Investigate courier and warehouse performance in greater detail.
- Develop predictive models for identifying potentially late orders.
- Introduce more advanced Power BI measures and drill-through analysis.

## 👨‍💻 Author

**Nirpalsinh Solanki**

Aspiring Data Analyst | SQL | Python | Excel | Power BI

- GitHub: [nirpalsolanki3473-arch](https://github.com/nirpalsolanki3473-arch)
- Project Repository: [Order Delivery Performance Analysis](https://github.com/nirpalsolanki3473-arch/order)

---

⭐ If you find this project useful, feel free to explore the repository and its analysis files.
