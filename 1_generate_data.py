"""Step 1: create SAMPLE data for an online farm-inputs store.
All numbers are made up with a fixed random seed. They are not any company's real data."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)

# category: (average price, products, monthly demand pattern Jan..Dec)
# Assumption: demand rises in the Kharif (Jun-Sep) and Rabi (Oct-Jan) crop seasons.
categories = {
    "Insecticides":      (620, 6, [.8, .9, .9, .7, .7, 1.1, 1.6, 1.8, 1.5, 1.1, .9, .8]),
    "Fungicides":        (680, 6, [1.0, .9, .8, .6, .6, 1.0, 1.6, 1.7, 1.4, 1.2, 1.1, 1.0]),
    "Herbicides":        (540, 4, [.9, .6, .5, .5, .8, 1.8, 1.9, 1.1, .7, .9, 1.4, 1.2]),
    "Bio-fertilizers":   (430, 5, [.9, .8, .8, .7, .9, 1.5, 1.4, 1.1, .9, 1.4, 1.3, 1.0]),
    "Micronutrients":    (390, 4, [1.0, 1.0, .8, .7, .7, 1.0, 1.3, 1.4, 1.2, 1.1, 1.1, 1.0]),
    "Growth regulators": (710, 3, [1.1, 1.2, .9, .7, .7, .8, 1.1, 1.3, 1.3, 1.1, 1.0, 1.0]),
}
states = {"Madhya Pradesh": .20, "Maharashtra": .19, "Uttar Pradesh": .15, "Rajasthan": .12,
          "Gujarat": .11, "Karnataka": .10, "Andhra Pradesh": .07, "Punjab": .06}

products = []
for cat, (price, count, _) in categories.items():
    for n in range(1, count + 1):
        products.append({"product_id": f"{cat[:3].upper()}-{n:02d}", "product": f"{cat} product {n}", "category": cat,
                         "unit_price": int(price * rng.uniform(.6, 1.5)), "popularity": rng.uniform(.5, 1.5),
                         "lead_time_days": int(rng.integers(7, 22))})
products = pd.DataFrame(products)

rows, order_no = [], 1
for day in pd.date_range("2025-01-01", "2025-12-31"):
    season = products["category"].map(lambda c: categories[c][2][day.month - 1])
    weight = (season * products["popularity"]).to_numpy()
    for _ in range(rng.poisson(38 * season.mean())):
        p = products.iloc[rng.choice(len(products), p=weight / weight.sum())]
        status = rng.choice(["Delivered", "Returned", "Cancelled"], p=[.86, .06, .08])
        rows.append([order_no, day.date(), rng.choice(list(states), p=list(states.values())),
                     p.product_id, int(rng.choice([1, 2, 3, 5], p=[.55, .25, .13, .07])), status])
        order_no += 1
orders = pd.DataFrame(rows, columns=["order_id", "order_date", "state", "product_id", "quantity", "status"])

# Current stock: between 3 and 60 days of December sales
dec = orders[pd.to_datetime(orders.order_date).dt.month == 12].groupby("product_id").quantity.sum() / 31
products["stock_units"] = (products.product_id.map(dec).fillna(.5) * rng.uniform(3, 60, len(products))).round().astype(int)

products.drop(columns="popularity").to_csv("products.csv", index=False)
orders.to_csv("orders.csv", index=False)
print(len(orders), "orders and", len(products), "products saved")
