# Lesson 10 — Styling, Theming, Annotations, and Shapes

## Styling layers, from global to local

Apply style decisions top-down so a change cascades:

1. **Template** — the theme: fonts, colors, grid styles. One name restyles the whole figure.
2. **Layout** — title, margins, legend, axes, background.
3. **Trace** — markers, lines, hover text per series.
4. **Annotation/shape** — callouts and reference geometry on top of data.

## Templates

`plotly.io` ships templates; `"plotly"`, `"plotly_white"`, `"plotly_dark"`, `"ggplot2"`, `"seaborn"`, `"simple_white"`, plus `"none"`. Set per figure (`template=` in px, `fig.update_layout(template=...)` in go) or globally via `pio.templates.default`.

```python
import plotly.express as px
import plotly.io as pio

tips = px.data.tips()
print(sorted(pio.templates))

fig = px.scatter(tips, x="total_bill", y="tip", color="day", template="plotly_white")
fig.update_layout(title="plotly_white template")
fig
```

```python
# px accepts template inline too; compare ggplot2 by regenerating
px.scatter(tips, x="total_bill", y="tip", color="day", template="ggplot2", title="ggplot2 template")
```

## Color: discrete sequences and continuous scales

Discrete series draw from `color_discrete_sequence` (any named px palette, or hex lists). Numeric color uses `color_continuous_scale`; `color_continuous_midpoint` pins a center (essential for diverging data). `pio.templates` also exposes every template's palette (`layout.template.layout.colorway`).

```python
fig = px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="day",
    color_discrete_sequence=px.colors.qualitative.Safe,
    title="Custom discrete palette (Safe)",
)
fig
```

```python
px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="size",
    color_continuous_scale="RdYlBu_r",
    color_continuous_midpoint=3,
    title="Continuous scale with a pinned midpoint",
)
```

```python
# Named swatch galleries to explore interactively (figure-of-palettes helpers)
px.colors.qualitative.swatches()
```

```python
# Every diverging scale, side by side
px.colors.diverging.swatches()
```

## Layout: title, margins, fonts, backgrounds

Titles can be dicts with `text`/`font`/`x` alignment. `margin` frees space for annotations; `paper_bgcolor` styles the figure canvas while `plot_bgcolor` styles the plotting area.

```python
import plotly.graph_objects as go

fig = go.Figure(
    go.Scatter(x=[1, 2, 3], y=[1, 9, 4], mode="lines+markers", name="series")
)
fig.update_layout(
    title={"text": "Fully styled layout", "font": {"size": 24, "color": "darkslateblue"}, "x": 0.05},
    font={"family": "Arial", "size": 14, "color": "slategray"},
    width=700,
    height=450,
    margin={"l": 70, "r": 40, "t": 80, "b": 60},
    paper_bgcolor="whitesmoke",
    plot_bgcolor="white",
    showlegend=True,
)
fig.update_xaxes(showgrid=True, gridcolor="#e6e6e6", zeroline=False)
fig.update_yaxes(showgrid=True, gridcolor="#e6e6e6", zeroline=False)
fig
```

## Axes: ranges, ticks, type, formatting

Axes are dictionaries of the same names plotly.js uses: `title`, `range`, `type` (`"log"`, `"date"`, `"category"`), `tickangle`, `tickformat` (d3 number/date formats), `dtick` (step), `exponentformat`. Category order is controlled with `categoryorder`/`categoryarray`.

```python
fig = px.scatter(tips, x="total_bill", y="tip")
fig.update_layout(title="Restyled axes")
fig.update_xaxes(
    title="Total bill ($)",
    range=[0, 55],
    dtick=10,
    tickangle=-30,
    showline=True, linecolor="black", mirror=True,
)
fig.update_yaxes(
    title="Tip ($)",
    type="log",
    tickformat=".1f",
)
fig
```

## Legends: placement, grouping, and ordering

Legend placement lives in `layout.legend` (`x`/`y`, `orientation`, backgrounds). Per-trace fields control behaviour: `legendgroup` makes legend toggles act on a whole cluster of traces, `legendgrouptitle` labels that cluster, and `legendrank` fixes entry order independent of draw order.

```python
fig = go.Figure()
for rank, gender in enumerate(["Female", "Male"], start=1):
    subset = tips[tips["sex"] == gender]
    fig.add_trace(
        go.Scatter(
            x=subset["total_bill"], y=subset["tip"], mode="markers",
            name=f"{gender} · tips",
            legendgroup=gender,
            legendgrouptitle={"text": gender},
            legendrank=rank,
        )
    )
    fig.add_trace(
        go.Bar(
            x=[gender], y=[subset["total_bill"].mean()],
            name=f"{gender} · mean bill",
            legendgroup=gender,
            legendrank=rank,
            marker_color="#2a9d8f",
        )
    )

fig.update_layout(
    title="Grouped legend: one toggle hides both of a group's traces",
    legend={"orientation": "v", "x": 1.02, "xanchor": "left", "y": 1, "bgcolor": "rgba(0,0,0,0)"},
)
fig
```

## Annotations and shapes

`add_annotation` places labelled arrows; `add_shape` draws reference geometry (lines, rects, circles, paths) in either `"data"` or `"paper"` coordinates. `add_vline`/`add_hline`/`add_vrect` are convenience wrappers.

```python
import numpy as np

xs = np.linspace(0, 10, 100)
ys = np.sin(xs)

fig = go.Figure(go.Scatter(x=xs, y=ys, mode="lines", name="sin"))
fig.add_shape(
    type="rect", x0=2, x1=4, y0=-1.2, y1=1.2,
    fillcolor="gold", opacity=0.2, line={"width": 0},
)
fig.add_vline(x=7.85, line={"color": "firebrick", "dash": "dot"})
fig.add_annotation(x=7.85, y=0.9, text="peak", showarrow=True, arrowhead=2, ax=-60, ay=-40)
fig.add_annotation(
    x=3, y=1.35, text="region of interest", showarrow=False, font={"color": "goldenrod"}
)
fig.update_layout(title="Shapes and annotations")
fig
```

## Reusable custom theme

Define a dict of layout defaults once and merge it into any figure — a lightweight alternative to registering a full pio template. Applied here to NPR category revenue from `data/sales.csv`.

```python
from pathlib import Path

import pandas as pd

HOUSE_STYLE = {
    "template": "plotly_white",
    "font": {"family": "Arial", "size": 13, "color": "#333"},
    "title": {"x": 0.02},
    "margin": {"l": 60, "r": 30, "t": 60, "b": 50},
    "colorway": ["#264653", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"],
}

DATA = Path("data") if Path("data").is_dir() else Path("../data")
sales = pd.read_csv(DATA / "sales.csv")
category_npr = sales.groupby("category", as_index=False)["revenue"].sum()

fig = px.bar(category_npr, x="category", y="revenue")
fig.update_layout(
    template=HOUSE_STYLE["template"],
    font=HOUSE_STYLE["font"],
    margin=HOUSE_STYLE["margin"],
    colorway=HOUSE_STYLE["colorway"],
    title={"text": "House style applied to NPR category revenue", "x": HOUSE_STYLE["title"]["x"]},
    yaxis_title="revenue (NPR)",
)
fig
```

## Recap

- Theme with `template` first; then layout, then traces, then annotations.
- Discrete palettes via `color_discrete_sequence`; continuous via `color_continuous_scale` and a pinned midpoint.
- Axes are plain dicts: range/type/dtick/tickformat/categoryorder.
- Legends cluster with `legendgroup` and order with `legendrank`.
- `add_shape`/`add_annotation` and the `add_vline`/`add_hline`/`add_vrect` helpers add reference layers.
