# Sales Data Dashboard

**Live demo:** [https://ryadlagdim.github.io/sales-data-dashboard/output/dashboard.html](https://ryadlagdim.github.io/sales-data-dashboard/output/dashboard.html)

Builds a self-contained, interactive HTML sales dashboard from a CSV dataset using Python, pandas and plotly. Open the result in any browser, no server needed.

## Screenshots

![Dashboard](screenshots/dashboard.png)

Responsive from 375px phones to wide desktops:

<img src="screenshots/mobile.png" alt="Mobile view" width="260">

## What it does

1. `data/generate_dataset.py` creates a reproducible 3,000-row e-commerce dataset (channels, segments, products, quantities, prices).
2. `dashboard/build_dashboard.py` computes the KPIs and renders a dark-themed `output/dashboard.html` with:
   - KPI cards: total revenue, number of sales, average sale, top product
   - monthly revenue line chart
   - revenue by product (bar)
   - revenue share by channel (pie)
   - segment-to-product sunburst

All charts are interactive (hover, zoom, toggle series) thanks to plotly.

## Requirements

```bash
pip install pandas plotly
```

## Run

```bash
python data/generate_dataset.py        # first time only
python dashboard/build_dashboard.py    # writes output/dashboard.html
```

Then open `output/dashboard.html` in a browser.

## Structure

```
data/generate_dataset.py       # seeded synthetic dataset generator
data/subscriptions.csv         # the dataset
dashboard/build_dashboard.py   # KPI + chart builder
output/dashboard.html          # the generated dashboard (committed)
```
