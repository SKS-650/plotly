# Lesson 04 — Hierarchy and Part-to-Whole: Sunburst, Treemap, Icicle

## Why hierarchies need their own charts

A pie can show one level of composition. Real data is usually nested: day → meal time → sex, or region → country → product. Plotly has three space-filling visualisations for nested part-to-whole structure, all fed the **same tidy data** via the `path` argument:

- **Sunburst** — concentric rings; the innermost ring is the root of the hierarchy. Best for emphasising the top level and radial comparisons.
- **Treemap** — nested rectangles; area encodes value. Best for many leaves and exact relative sizes.
- **Icicle** — horizontal layered bands, read left-to-right. Same encoding as a sunburst without the polar distortion; compact for deep trees.

All three are built on the same `go.Sunburst`/`go.Treemap`/`go.Icicle` trace family and share `ids`/`parents`/`values` semantics.

## Sunburst from tidy data with `path`

Each `path` element becomes one ring; `values` sizes the leaves and parents auto-aggregate.

```python
import plotly.express as px

tips = px.data.tips()

px.sunburst(
    tips,
    path=["day", "time", "sex"],
    values="total_bill",
    title="Where the money comes from: day → meal → sex",
)
```

## Reading and styling a sunburst

Helpful `branchvalues` modes: `"total"` (parent value includes children — px uses this) vs `"remainder"`. Trace styling options control ring geometry.

```python
fig = px.sunburst(
    tips,
    path=["day", "time"],
    values="total_bill",
    color="day",
)
fig.update_traces(
    branchvalues="total",
    insidetextorientation="radial",
    marker={"line": {"width": 2, "color": "white"}},
)
fig.update_layout(title="Stylised sunburst with radial labels")
fig
```

## Treemap: area-exact hierarchy

Identical call signature — swap the function. `color` with a numeric column shades rectangles by an independent metric, and `color_continuous_scale` picks the palette.

```python
gapminder = px.data.gapminder()
latest = gapminder[gapminder["year"] == gapminder["year"].max()]

px.treemap(
    latest,
    path=[px.Constant("world"), "continent", "country"],
    values="pop",
    color="lifeExp",
    color_continuous_scale="RdBu",
    title="World population, shaded by life expectancy",
)
```

## Icicle: linear hierarchy bands

```python
px.icicle(
    tips,
    path=["day", "time", "sex"],
    values="total_bill",
    title="Icicle: same hierarchy, linear layout",
)
```

## The explicit trace form: ids and parents

When your data is already a node list (not tidy observations), build the trace directly with `ids` and `parents`. This is also the escape hatch for graphs px cannot express — illustrated here with a Nepali sales hierarchy in NPR '000.

```python
import plotly.graph_objects as go

nodes = go.Sunburst(
    ids=["Nepal sales", "Bagmati", "Koshi", "Bagmati-Electronics", "Bagmati-Clothing", "Koshi-Electronics"],
    labels=["Nepal sales", "Bagmati", "Koshi", "Electronics", "Clothing", "Electronics"],
    parents=["", "Nepal sales", "Nepal sales", "Bagmati", "Bagmati", "Koshi"],
    values=[350, 200, 150, 120, 80, 150],   # with branchvalues="total",
    branchvalues="total",                    # every parent value >= sum(children)
)
fig = go.Figure(nodes)
fig.update_layout(title="Explicit ids/parents sunburst: Nepali sales hierarchy (NPR '000)")
fig
```

## Choosing between the three

- Few top-level categories, story is radial share → sunburst.
- Many leaves, comparing areas matters → treemap.
- Deep hierarchy, printed/report context → icicle.

One hierarchy can be worth rendering two ways: the treemap for precision, the sunburst for narrative flow.

## Recap

- `px.sunburst` / `px.treemap` / `px.icicle` share the `path=[...]` + `values=` tidy interface.
- `branchvalues="total"` defines how parent values relate to children.
- Explicit traces use `ids` + `parents` when data is already node-shaped.
- Add `color`/`color_continuous_scale` to encode a second metric on the same hierarchy.
