# Lesson 06 — 2D Intensity: Heatmaps, Density, Contours, Images

## Two-dimensional intensity charts

When the *relationship between two variables* is itself the subject, you need a chart with two value axes:

- **Heatmap** — a matrix rendered as colour; rows/columns are categories or grid coordinates.
- **2D histogram / density heatmap** — counts or aggregates of many points binned on both axes.
- **Contour** — level curves of a surface z(x, y); the continuous analogue of a heatmap.
- **Image (`imshow`)** — raw matrices or images rendered on the same infrastructure.

## Heatmaps with `go.Heatmap`

Supply a 2D array plus optional axis tick labels. `colorscale` and `colorbar` control the legend mapping.

```python
import numpy as np
import plotly.graph_objects as go

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
weeks = [f"W{w}" for w in range(1, 11)]
rng = np.random.default_rng(7)
load = rng.integers(10, 90, size=(len(weeks), len(days)))

fig = go.Figure(
    go.Heatmap(
        z=load,
        x=days,
        y=weeks,
        colorscale="Viridis",
        colorbar={"title": "Utilisation %"},
    )
)
fig.update_layout(title="Server utilisation by week and weekday")
fig
```

## `px.imshow`: the tidy-grid heatmap

`imshow` renders any 2D structure (DataFrame, numpy array, image) and is the fastest route to a labelled heatmap. `text_auto=True` prints the cell values into the cells; `aspect="auto"` lets cells be rectangular.

```python
import plotly.express as px

tips = px.data.tips()
matrix = tips.corr(numeric_only=True)

px.imshow(
    matrix,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation matrix of the tips dataset",
    aspect="auto",
)
```

## Aggregated category-vs-category heatmaps

Pivot your tidy data first, then `imshow` the pivot. Colour scale normalisation (`zmin`/`zmax` or `color_continuous_midpoint`) keeps comparisons honest across figures.

```python
pivot = tips.pivot_table(index="day", columns="size", values="tip", aggfunc="mean")

px.imshow(
    pivot,
    text_auto=".2f",
    labels={"color": "mean tip"},
    color_continuous_scale="Blues",
    title="Mean tip by day and party size",
)
```

## 2D density of scatter points

`px.density_heatmap` bins both axes and colours by count; `nbinsx`/`nbinsy` set the target bin grid. It answers "where do points concentrate?" without overplotting.

```python
px.density_heatmap(
    tips,
    x="total_bill",
    y="tip",
    nbinsx=30,
    nbinsy=30,
    color_continuous_scale="Hot",
    title="2D density of bills vs tips",
)
```

```python
# Same data as contours; note marginal= belongs to the scatter/histogram family,
# so attach marginals there — density_contour itself has no marginal parameter.
px.density_contour(
    tips,
    x="total_bill",
    y="tip",
    title="Density contours of bills vs tips",
)
```

## Explicit contour levels of a surface

`go.Contour` plots z=f(x, y) with `contours` controlling level spacing and labelling; `contours_coloring="lines"` yields classic labelled isolines.

```python
x = np.linspace(-2, 2, 60)
y = np.linspace(-2, 2, 60)
X, Y = np.meshgrid(x, y)
Z = np.sin(1.5 * X) * np.cos(1.5 * Y)

fig = go.Figure(
    go.Contour(
        z=Z,
        x=x,
        y=y,
        colorscale="Portland",
        contours={"start": -0.9, "end": 0.9, "size": 0.15, "showlabels": True},
        colorbar={"title": "z"},
    )
)
fig.update_layout(title="Contours of sin(1.5x)·cos(1.5y)")
fig
```

## Recap

- `go.Heatmap` for raw matrices with explicit axes; `px.imshow` for tidy grids, pivots, and images.
- `density_heatmap` / `density_contour` bin or smooth many points on two axes.
- `go.Contour` gives explicit control of level start/end/step and labels.
- Always state your colour scale: `colorscale`, `zmin`/`zmax`, `color_continuous_midpoint`.
