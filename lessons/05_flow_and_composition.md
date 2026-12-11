# Lesson 05 — Flow and Composition: Waterfall, Funnel, Sankey, Parallel Charts

## Charts for processes and flows

These four chart families answer questions a bar chart cannot:

- **Waterfall** — how an opening value is incremented/decremented into a closing value (P&L bridges, variance analysis).
- **Funnel** — attrition across ordered process stages (sign-up → checkout).
- **Sankey** — volume flowing between nodes across stages; find the big transfer paths at a glance.
- **Parallel categories/coordinates** — multivariate structure: how category combinations or numeric axes compare across every row.

## Waterfall: the `measure` array is the whole trick

Each bar is tagged in `measure`:

- `"absolute"` — an initial or total bar;
- `"relative"` — a positive (increases) or negative (decreases) delta, drawn floating;
- `"total"` — a computed subtotal.

```python
import plotly.graph_objects as go

fig = go.Figure(
    go.Waterfall(
        x=["Opening stock value", "Festival sales", "Dashain returns", "Kathmandu rent", "Taxes & VAT", "Net margin"],
        measure=["absolute", "relative", "relative", "relative", "relative", "total"],
        y=[1_000_000, 620_000, -80_000, -350_000, -120_000, None],   # NPR; None -> auto-computed totals
        text="+%",
        textposition="outside",
        connector={"line": {"color": "grey", "dash": "dot"}},
    )
)
fig.update_layout(title="P&L bridge for a Nepali retailer (NPR)", yaxis_title="Amount (NPR)")
fig
```

## Funnel

`px.funnel` keeps stage order as given; hover reports the absolute loss and percentage between neighbouring stages.

```python
import plotly.express as px

stages = ["Ad impression", "Product page", "Add to cart", "Checkout", "Delivered order"]
counts = [100000, 42000, 21000, 8300, 6100]

px.funnel(
    x=stages,
    y=counts,
    title="Checkout funnel for a Kathmandu online store",
)
```

## Sankey: nodes, links, and flows

A Sankey needs two aligned arrays: a **node** definition (labels) and a **link** definition (`source`/`target` indices into nodes, plus `value`). Extra link attributes (`color`, custom hover) attach to the link array.

```python
labels = ["Enquiries", "Nurtured", "Quoted", "Negotiating", "Won", "Lost"]

fig = go.Figure(
    go.Sankey(
        node={"label": labels, "pad": 18, "thickness": 20, "line": {"color": "white", "width": 1}},
        link={
            "source": [0, 0, 1, 1, 2, 3, 3],
            "target": [1, 2, 2, 3, 3, 4, 5],
            "value": [80, 20, 15, 60, 18, 35, 43],
            "color": ["#636efa", "#ef553b", "#00cc96", "#ab63fa", "#19d3f3", "#ffa15a", "#ff6699"],
        },
    )
)
fig.update_layout(title="Nepali dealership pipeline Sankey (drag nodes to reflow)")
fig
```

## Parallel categories: multi-dimensional categorical structure

Each column is a variable; each ribbon's width is the number of rows sharing that category combination. `color` shades ribbons by a statistic of a numeric column via `color_continuous_scale`.

```python
px.parallel_categories(
    px.data.tips(),
    dimensions=["day", "time", "sex"],
    color="total_bill",
    title="How day/time/sex combinations co-occur, shaded by mean bill",
)
```

## Parallel coordinates: comparing many numeric axes per row

`px.parallel_coordinates` needs numeric-coded dimensions; `labels` maps codes back to readable names, `range` and `colorscale` control the axis render.

```python
iris = px.data.iris()
iris_num = iris.drop(columns=["species_id"])

dims = [c for c in iris_num.columns if c != "species"]

px.parallel_coordinates(
    iris_num,
    dimensions=dims,
    color=iris["species_id"],
    labels={c: c.replace("_", " ") for c in dims},
    title="Iris measurements on parallel axes, colored by species",
)
```

## Recap

- Waterfall behaviour is defined per bar by `measure`; totals can use `None` — the bridge here is a Nepali retailer's NPR P&L.
- Funnels show ordered attrition; hover gives stage-to-stage loss.
- Sankeys need aligned `node` and indexed `link` arrays; they are interactive (drag nodes).
- Parallel categories and coordinates expose multivariate structure that pairwise charts miss.
