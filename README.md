# Farm Inputs Sales and Stock Dashboard

A small analysis for an online store that sells farm inputs such as fertilizers, insecticides and fungicides.

**The data is made up.** `1_generate_data.py` creates it with a fixed random seed. It is not any company's real data, so the results show the method, not market facts.

## Questions it answers
1. Which categories and states bring in the most sales?
2. Which months does each category sell in?
3. How many orders are returned or cancelled?
4. Which products should be reordered now?

## How it works
| File | What it does |
|---|---|
| `1_generate_data.py` | Creates `orders.csv` and `products.csv` |
| `2_queries.sql` | SQL for sales, returns and stock cover |
| `3_analyse.py` | Loads the CSV files into SQLite, runs the SQL and builds the dashboard |
| `template.html` | Dashboard layout and filters |
| `dashboard.html` | Finished dashboard. Open it in any browser |

**Reorder rule:** days of stock left = stock ÷ average units sold per day in the last 30 days. A product is flagged when this is shorter than the supplier's delivery time.

## Run it
```
pip install pandas numpy
python 1_generate_data.py
python 3_analyse.py
```

## Limits
- Seasonal demand, prices and return rates are assumptions set in the code.
- The reorder rule does not include safety stock or the coming season's demand.

Built by Alaika Sadana with AI assistance.
