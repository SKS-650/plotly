# Lesson 09 — Subplots, Multiple Axes, and Combined Figures

## Why subplot grids

Dashboards and comparative analysis need several charts in one figure. Plotly composes them in a **grid of Cartesian (`"xy"`) subplots**, each with its own traces and axes. Two tools matter:

- `plotly.subplots.make_subplots` — allocate the grid (rows/cols, shared axes, titles, mixed types);
- `fig.add_trace(trace, row=, col=)` — place a trace in one grid cell.

Everything you learned about traces and layout still applies; subplot-specific styling goes through `update_xaxes(row=..., col=...)`.

## Basic grid with shared axes

`shared_xaxes="all"` / `shared_yaxes="all"` link zoom/pan across panels; `subplot_titles` adds per-panel headers.

```python
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

tips = px.data.tips()

fig = make_subplots(
    rows=1,
    cols=2,
    subplot_titles=("Bills by day", "Tips by day"),
    shared_yaxes="columns",
)

for col, (y, trace_type) in enumerate(
    [("total_bill", go.Box), ("tip", go.Box)], start=1
):
    for day, subset in tips.groupby("day"):
        fig.add_trace(
            trace_type(x=[day] * len(subset), y=subset[y], name=f"{day}", showlegend=False),
            row=1,
            col=col,
        )

fig.update_layout(title="Side-by-side box panels sharing the y axis")
fig.update_xaxes(categoryorder="array", categoryarray=["Thur", "Fri", "Sat", "Sun"])
fig
```

## Mixed chart types in a grid

A grid cell's plot type is declared in `specs`: `"xy"` (default Cartesian), `"domain"` (pie/sunburst/parcoords families), `"scene"` (3D), or `"mapbox"` — so one figure can legitimately mix a bar, a scatter, and a donut.

```python
fig = make_subplots(
    rows=2,
    cols=2,
    specs=[
        [{"type": "xy"}, {"type": "xy"}],
        [{"type": "domain"}, {"type": "xy"}],
    ],
    subplot_titles=("Bar", "Scatter", "Donut", "Histogram"),
)

day_totals = tips.groupby("day", as_index=False)["total_bill"].sum()
fig.add_trace(go.Bar(x=day_totals["day"], y=day_totals["total_bill"], name="total"), row=1, col=1)
fig.add_trace(go.Scatter(x=tips["total_bill"], y=tips["tip"], mode="markers", name="tips"), row=1, col=2)

smoker = tips.groupby("smoker", as_index=False)["total_bill"].sum()
fig.add_trace(go.Pie(labels=smoker["smoker"], values=smoker["total_bill"], hole=0.4), row=2, col=1)
fig.add_trace(go.Histogram(x=tips["size"], name="party size"), row=2, col=2)

fig.update_layout(title="Mixed-type subplot grid", height=650)
fig
```

## Secondary y axis

`secondary_y=True` in the cell spec creates a right-hand axis. Pass `secondary_y=True` when adding the trace and title both axes afterwards.

```python
stocks = px.data.stocks()

fig = make_subplots(specs=[[{"secondary_y": True}]])

fig.add_trace(
    go.Scatter(x=stocks["date"], y=stocks["AAPL"], name="AAPL", line={"color": "#636efa"}),
    secondary_y=False,
)
fig.add_trace(
    go.Scatter(x=stocks["date"], y=stocks["AMZN"], name="AMZN", line={"color": "#ef553b"}),
    secondary_y=True,
)

fig.update_yaxes(title_text="AAPL price", secondary_y=False)
fig.update_yaxes(title_text="AMZN price", secondary_y=True)
fig.update_layout(title="Two series, two y scales")
fig
```

## Spanning cells: one panel across two columns

`specs` supports `colspan`/`rowspan` so a panel can span multiple grid cells; spanned-over cells are set to `None`.

```python
fig = make_subplots(
    rows=2,
    cols=2,
    specs=[
        [{"colspan": 2}, None],
        [{}, {}],
    ],
    subplot_titles=("Wide trend panel", "Panel A", "Panel B"),
)

fig.add_trace(go.Scatter(x=tips["total_bill"], y=tips["tip"], mode="markers"), row=1, col=1)
fig.add_trace(go.Histogram(x=tips["total_bill"], name="bills"), row=2, col=1)
fig.add_trace(go.Histogram(x=tips["tip"], name="tips"), row=2, col=2)

fig.update_layout(title="Top panel spans both columns")
fig
```

## Layering different trace types on one axis

Subplots are for separate axes. To **overlay** (bar totals with a line average on the same axes), just add traces to the default axes — no make_subplots needed. px users can `add_trace` onto a px figure, or reach for `go.Figure` directly.

```python
monthly = tips.groupby("day", as_index=False).agg(
    mean_bill=("total_bill", "mean"), mean_tip=("tip", "mean")
)

fig = go.Figure()
fig.add_bar(x=monthly["day"], y=monthly["mean_bill"], name="mean bill")
fig.add_scatter(
    x=monthly["day"], y=monthly["mean_tip"], name="mean tip",
    yaxis="y2", line={"dash": "dot", "width": 3},
)
fig.update_layout(
    title="Overlaying trace types with a helper y axis",
    yaxis={"title": "bill"},
    yaxis2={"title": "tip", "overlaying": "y", "side": "right"},
)
fig
```

## Recap

- `make_subplots(rows, cols, specs, shared_xaxes, shared_yaxes, subplot_titles)` allocates the canvas.
- `specs` entry types: `"xy"`, `"domain"`, `"scene"`, `"mapbox"`; `None` skips a cell; `colspan`/`rowspan` span panels.
- `add_trace(..., row=, col=)` places traces; `secondary_y` handles a right-hand axis.
- Overlays do not need subplots: multiple traces on shared axes, or a helper `yaxis2`.
