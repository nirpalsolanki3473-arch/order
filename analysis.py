"""Delivery Delay Analysis. Data is SYNTHETIC, with delay patterns built in for practice."""
import numpy as np, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

rng = np.random.default_rng(42)
n = 5000
df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "order_date": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D"),
    "warehouse": rng.choice(["Chicago", "Dallas", "Atlanta", "Phoenix"], n, p=[.4, .25, .2, .15]),
    "courier": rng.choice(["Courier A", "Courier B", "Courier C"], n, p=[.4, .35, .25]),
    "order_value_usd": rng.integers(10, 500, n),
    "promised_days": rng.choice([3, 4, 5], n),
})
slow = (df.warehouse == "Chicago") & (df.order_date.dt.month >= 10)
df["dispatch_days"] = rng.integers(0, 3, n) + slow * rng.integers(0, 3, n)
df["transit_days"] = rng.integers(1, 4, n) + (df.courier == "Courier C") * rng.integers(0, 3, n)

# Clean: in real data, check these before analysing
df = df.drop_duplicates("order_id").dropna()
df["delivery_days"] = df.dispatch_days + df.transit_days
df["is_late"] = (df.delivery_days > df.promised_days).astype(int)
df.to_csv("orders.csv", index=False, date_format="%Y-%m-%d")

print("Late rate:", round(df.is_late.mean() * 100, 2))
for col in ["warehouse", "courier", "promised_days", df.order_date.dt.month]:
    print(df.groupby(col).is_late.agg(["count", "sum", "mean"]).round(3), "\n")
risk = (df.courier == "Courier C") | ((df.warehouse == "Chicago") & (df.order_date.dt.month >= 10))
print("Risk group:", risk.sum(), df[risk].is_late.mean(), "Others:", df[~risk].is_late.mean(),
      "Share of late:", df[risk].is_late.sum() / df.is_late.sum())

# Excel report driven by formulas
wb = Workbook(); s = wb.active; s.title = "Summary"; d = wb.create_sheet("Data")
d.append(list(df.columns))
for r in df.itertuples(index=False):
    d.append([r[0], r[1].date()] + [x.item() if hasattr(x, "item") else x for x in r[2:]])
for c in d["B"][1:]: c.number_format = "yyyy-mm-dd"
last = len(df) + 1
col = {name: f"Data!${d.cell(1, i).column_letter}$2:${d.cell(1, i).column_letter}${last}"
       for i, name in enumerate(df.columns, 1)}
s.append(["Delivery Delay Report (synthetic data)"])
s.append(["Total sales (USD)", f"=SUM({col['order_value_usd']})"]); s["B2"].number_format = "$#,##0"
s.append(["Overall late rate", f"=AVERAGE({col['is_late']})"]); s["B3"].number_format = "0.0%"
heads = [1]
for field in ["warehouse", "courier"]:
    s.append([]); s.append([field.title(), "Orders", "Late", "Late rate"]); heads.append(s.max_row)
    for v in sorted(df[field].unique()):
        i = s.max_row + 1
        s.append([v, f"=COUNTIFS({col[field]},A{i})", f"=SUMIFS({col['is_late']},{col[field]},A{i})",
                  f"=IFERROR(C{i}/B{i},0)"])
        s.cell(i, 4).number_format = "0.0%"
for ws in (s, d):
    for row in ws.iter_rows():
        for c in row: c.font = Font(name="Arial", bold=(ws is s and c.row in heads) or (ws is d and c.row == 1))
    for letter in "ABCDEFGHIJ": ws.column_dimensions[letter].width = 18
d.freeze_panes = "A2"
wb.save("delivery_report.xlsx")
