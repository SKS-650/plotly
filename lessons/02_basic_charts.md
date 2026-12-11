# Lesson 02 — Basic Charts: Scatter, Line, Bar, Area, Pie

## When to reach for each chart

- **Scatter / bubble** — relationship between two numeric variables; bubbles add a third encoded as size.
- **Line** — ordered variable (time, sequence) on the x axis.
- **Bar** — compare one numeric value across a small set of categories.
- **Area** — line charts where cumulative magnitude matters.
- **Pie / donut** — part-to-whole for a handful of slices; avoid beyond ~6 slices.

## Scatter: modes and bubble encoding

`mode` controls what is drawn: `"markers"`, `"lines"`, `"lines+markers"`, `"text"`. With px, `symbol` and `size` map columns to marker shape and area.

```python
import plotly.express as px

tips = px.data.tips()

px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="sex",
    symbol="time",
    size="size",
    opacity=0.75,
    title="Tips by bill size, sex, and meal",
)
```

## Line charts: wide vs tidy data

px handles two shapes of input:

- **tidy (long)** — one row per observation; color/symbol split lines automatically.
- **wide** — one column per series; px melts it for you.

```python
stocks = px.data.stocks()      # tidy dates, one price column per ticker
stocks.head()
```

```python
# Long form: one row per (date, ticker)
px.line(stocks, x="date", y=["AAPL", "GOOG", "AMZN"], title="Long input: list the value columns")
```

```python
# Same result the explicit way: melt to long, then color by ticker
long = stocks.melt(id_vars="date", var_name="ticker", value_name="price")
px.line(long, x="date", y="price", color="ticker", title="Melted input: color per ticker")
```

## Bar charts: grouping, stacking, and overlays

The single layout knob that changes bar behaviour is `barmode`: `"group"` (default), `"stack"`, `"relative"` (signed stack), or `"overlay"`.

```python
medals = px.data.medals_long()      # nation | medal | count
medals.head()
```

```python
px.bar(
    medals,
    x="nation",
    y="count",
    color="medal",
    barmode="group",
    title="Grouped (side-by-side) bars",
)
```

```python
px.bar(
    medals,
    x="nation",
    y="count",
    color="medal",
    barmode="stack",
    text="count",
    title="Stacked bars with value labels",
)
```

## Bars of a computed statistic

With tidy data you usually aggregate first, then plot. `color` then maps each aggregation group to its own bar segment.

```python
region_day = (
    tips.groupby(["day", "time"], as_index=False)["total_bill"]
    .mean()
    .round(2)
)
region_day
```

```python
px.bar(
    region_day,
    x="day",
    y="total_bill",
    color="time",
    barmode="overlay",
    title="Mean bill per day and meal (overlay)",
)
```

## Error bars

Any bar/scatter trace accepts `error_y` (or `error_x`) as a symmetric or per-point uncertainty band.

```python
daily = tips.groupby("day", as_index=False)["tip"].agg(
    mean_tip="mean", std_tip="std"
)
daily

px.bar(
    daily,
    x="day",
    y="mean_tip",
    error_y="std_tip",
    title="Mean tip per day with ±1 standard deviation whiskers",
)
```

## Area charts

`px.area` stacks by default; `groupnorm="percent"` normalises each x position to 100%, which makes stacked composition comparable across very different totals.

```python
weekday = tips.groupby(["day", "sex"], as_index=False)["total_bill"].sum()

px.area(
    weekday,
    x="day",
    y="total_bill",
    color="sex",
    line_shape="spline",
    title="Stacked area of total bills by sex",
)
```

## Pie and donut

`px.pie` takes `names` (slices) and `values` (sizes). A donut is just a pie with `hole` set; `pull` explodes one or more slices.

```python
smoker_totals = tips.groupby("smoker", as_index=False)["total_bill"].sum()

fig = px.pie(
    smoker_totals,
    names="smoker",
    values="total_bill",
    hole=0.45,
    title="Share of total bills: smokers vs non-smokers",
)
fig.update_traces(pull=[0.06, 0], textinfo="percent+label")
fig
```

## Bars from our running Nepali dataset

From here on, the course also carries a real-file dataset: `data/sales.csv` — Nepali months (`Baisakh`…`Chaitra`), provinces, product categories, revenue in NPR, and units (Lesson 12 builds its capstone on it). Reading a CSV and aggregating before plotting is the everyday px workflow, so we start using it early.

```python
from pathlib import Path

import pandas as pd

DATA = Path("data") if Path("data").is_dir() else Path("../data")
sales = pd.read_csv(DATA / "sales.csv")
sales.head()
```

```python
px.bar(
    sales.groupby("category", as_index=False)["revenue"].sum(),
    x="category",
    y="revenue",
    title="Annual revenue by product category (NPR)",
)
```

## Recap

- `mode` drives scatter/line rendering; px maps columns to color/symbol/size.
- Line inputs: tidy (`color=...`) or wide (`y=[cols]`).
- Bar behaviour is controlled by layout: `barmode` in `group|stack|relative|overlay`.
- Aggregate before you plot; `error_y` communicates uncertainty.
- Pie becomes a donut via `hole`; keep slice counts small.
- Aggregating before plotting also applies to CSVs: `data/sales.csv` (NPR revenue) will reappear in the styling lesson and the capstone.
