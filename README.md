# Delivery Delay Analysis
**Problem:** Customers receive orders after the promised date. Where is the delay, and what should be fixed first?

**Data:** 5,000 synthetic US orders (2025), values in USD. The delay patterns were built in, so this shows method, not real-world findings.

## Run
1. `pip install pandas numpy openpyxl`, then `python analysis.py`
2. Run `queries.sql` in MySQL (create the table, import `orders.csv`, run the queries).
3. Open `delivery_report.xlsx` for the formula-based summary.
4. Build the Power BI dashboard below.

## Power BI dashboard
Get Data > Text/CSV > `orders.csv`. Add these measures:

    Total Orders = COUNTROWS(orders)
    Late Orders = SUM(orders[is_late])
    Late Rate = DIVIDE([Late Orders], [Total Orders])
    Avg Dispatch Days = AVERAGE(orders[dispatch_days])
    Avg Transit Days = AVERAGE(orders[transit_days])

- Cards: Total Orders, Late Orders, Late Rate, Total Sales (USD)
- Measure: `Total Sales = SUM(orders[order_value_usd])`, formatted as $
- Bar charts: Late Rate by courier and by warehouse
- Line chart: Late Rate by month, with warehouse as legend
- Slicers: warehouse, courier, month

## Recommendations
1. Review Courier C's service level, or move urgent orders to A or B.
2. Add dispatch capacity in Chicago before October.
3. Test each change and compare late rates before and after.
