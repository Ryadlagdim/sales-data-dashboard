"""Build a self-contained interactive HTML dashboard from the dataset."""

import os

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "subscriptions.csv")
OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "output", "dashboard.html")

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sales Dashboard 2025</title>
<style>
  body {{ font-family: 'Segoe UI', sans-serif; background: #0f111a; color: #e6e9f0;
         margin: 0; padding: 24px; }}
  h1 {{ font-size: 22px; margin: 0 0 4px; }}
  .sub {{ color: #9aa3b2; margin-bottom: 20px; }}
  .kpis {{ display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }}
  .kpi {{ background: #181c2b; border-radius: 12px; padding: 16px 24px; min-width: 170px; }}
  .kpi .value {{ font-size: 26px; font-weight: 700; color: #66d9a8; }}
  .kpi .label {{ color: #9aa3b2; font-size: 13px; }}
  .chart {{ background: #181c2b; border-radius: 12px; padding: 12px; margin-bottom: 20px; }}
  .kpi {{ flex: 1 1 150px; min-width: 0; }}
  .chart {{ overflow: hidden; }}
  .chart .plotly-graph-div {{ max-width: 100%; }}
  @media (max-width: 600px) {{ body {{ padding: 14px; }} h1 {{ font-size: 19px; }} .kpi {{ padding: 12px 16px; }} .kpi .value {{ font-size: 22px; }} .chart {{ padding: 6px; }} }}
</style>
</head>
<body>
<h1>Sales Dashboard 2025</h1>
<div class="sub">Generated with Python, pandas and plotly. Hover any chart for details.</div>
<div class="kpis">{kpis}</div>
{charts}
</body>
</html>
"""


def load(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=["date"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def kpi_cards(df):
    cards = [
        (f"{df['revenue'].sum():,.0f}", "Total revenue"),
        (f"{len(df):,}", "Sales"),
        (f"{df['revenue'].mean():,.0f}", "Average sale"),
        (df.groupby("product")["revenue"].sum().idxmax(), "Top product"),
    ]
    return "\n".join(
        f'<div class="kpi"><div class="value">{v}</div><div class="label">{k}</div></div>'
        for v, k in cards
    )


def chart_div(fig, include_js):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#181c2b",
        plot_bgcolor="#181c2b",
        margin=dict(l=40, r=20, t=50, b=40),
    )
    return fig.to_html(full_html=False, include_plotlyjs=include_js)


def build():
    df = load()
    figs = [
        px.line(df.groupby("month")["revenue"].sum().reset_index(),
                x="month", y="revenue", title="Monthly revenue", markers=True),
        px.bar(df.groupby("product")["revenue"].sum().sort_values().reset_index(),
               x="revenue", y="product", orientation="h", title="Revenue by product"),
        px.pie(df, names="channel", values="revenue", title="Revenue share by channel"),
        px.sunburst(df, path=["segment", "product"], values="revenue",
                    title="Revenue: segment then product"),
    ]
    divs = [chart_div(fig, "cdn" if i == 0 else False) for i, fig in enumerate(figs)]
    charts = "\n".join(f'<div class="chart">{d}</div>' for d in divs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(TEMPLATE.format(kpis=kpi_cards(df), charts=charts))
    print(f"dashboard written to {OUT_PATH} ({os.path.getsize(OUT_PATH) // 1024} KB)")


if __name__ == "__main__":
    build()
