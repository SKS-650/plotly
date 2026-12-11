# Lesson 03 — Statistical Charts: Distributions and Comparisons

## The statistical chart toolkit

| Chart | Question it answers |
|---|---|
| Histogram | How is one numeric variable distributed? |
| ECDF | What fraction of values fall below x? |
| Box plot | Where are the quartiles/outliers, across categories? |
| Violin plot | What is the shape of each group's distribution? |
| Strip / swarm | Where does each individual observation sit? |

Plots answer distribution questions best in combination, so px lets you attach a **marginal** subplot to any chart via `marginal="box"|"violin"|"rug"|"histogram"`.

## Histograms: binning, counts, and normalisation

`nbins` is a *suggestion* — plotly.js picks pretty bin edges near it. The meaningful knob is `histnorm`:

- `""` (count), `"probability density"` (area = 1), `"percent"`, `"probability"`.

```python
import plotly.express as px

tips = px.data.tips()

px.histogram(
    tips,
    x="total_bill",
    nbins=40,
    marginal="box",
    title="Distribution of bills with a box marginal",
)
```

```python
# Compare two groups on a shared, transparent scale
px.histogram(
    tips,
    x="total_bill",
    color="time",
    barmode="overlay",
    histnorm="probability density",
    opacity=0.6,
    nbins=30,
    title="Overlaid density-normalised histograms",
)
```

## Cumulative distributions

An ECDF reads directly: pick a value on the x axis, read the fraction of data at or below it on the y axis. Great for percentile questions and comparing groups without bin artefacts.

```python
px.ecdf(tips, x="total_bill", color="day", title="ECDF of bill size by day")
```

## Box plots

`px.box` gives quartiles, whiskers, and outlier points. Key options: `points` (`"all"|"outliers"|"suspectedoutliers"|False`), `notched=True` for the confidence-interval notch, and `color` for grouped boxes.

```python
px.box(
    tips,
    x="day",
    y="total_bill",
    color="sex",
    notched=True,
    points="suspectedoutliers",
    title="Bill distribution by day, split by sex",
)
```

## Violin plots

A violin is a mirrored kernel-density estimate: it shows *shape* where a box shows only summary statistics. Use `go.Violin` when you want a **split** violin — two groups mirrored around one axis — which px cannot express directly.

```python
import plotly.graph_objects as go

fig = go.Figure()
for sex, side in [("Male", "positive"), ("Female", "negative")]:
    subset = tips[tips["sex"] == sex]
    fig.add_trace(
        go.Violin(
            x=subset["day"],
            y=subset["total_bill"],
            side=side,
            name=sex,
            legendgroup=sex,
            box_visible=True,
            meanline_visible=True,
            points="outliers",
        )
    )
fig.update_traces(width=0.9)
fig.update_layout(title="Split violins: one half per sex", violingap=0)
fig
```

## Strip plots

Strip plots put every raw observation on the axis — no binning, no summary statistics — so they pair naturally with box plots when individual points matter.

```python
px.strip(
    tips,
    x="day",
    y="tip",
    color="sex",
    stripmode="overlay",
    title="Every individual tip, by day and sex",
)
```

## Combining marginal plots deliberately

Marginals are ordinary subplots; requesting them on a scatter shows the joint relationship plus each axis's univariate distribution.

```python
px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="sex",
    marginal_x="histogram",
    marginal_y="box",
    title="Scatter with per-axis marginals",
)
```

## Recap

- Histograms: tune `histnorm` more than bin counts; overlay with opacity for comparisons.
- ECDFs replace binned comparisons when percentiles matter.
- Boxes summarise; violins show shape; strips show individuals.
- Marginal subplots (`marginal=`, `marginal_x=`, `marginal_y=`) combine views cheaply.
- Split violins and grouped boxes are the standard category-vs-category comparisons.
