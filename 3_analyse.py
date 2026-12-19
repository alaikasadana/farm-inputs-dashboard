"""Step 2: load the CSV files into SQLite, run the SQL, and build dashboard.html."""
import json, re, sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")
pd.read_csv("orders.csv").to_sql("orders", con, index=False)
pd.read_csv("products.csv").to_sql("products", con, index=False)

blocks = re.split(r"-- name: (\w+)\n", open("2_queries.sql", encoding="utf-8").read())[1:]
results = {name: pd.read_sql(sql, con) for name, sql in zip(blocks[::2], blocks[1::2])}

for name in ["kpis", "revenue_by_category", "revenue_by_state", "top_products"]:
    print(f"\n{name}\n{results[name].to_string(index=False)}")
stock = results["stock_cover"]
print("\nProducts to reorder now (cover shorter than supplier lead time):",
      (stock.days_of_cover < stock.lead_time_days).sum(), "of", len(stock))

data = {"detail": results["monthly_detail"].to_dict("records"), "stock": stock.to_dict("records")}
page = open("template.html", encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data))
open("dashboard.html", "w", encoding="utf-8").write(page)
print("\ndashboard.html created")
