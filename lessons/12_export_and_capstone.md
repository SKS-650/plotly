# Lesson 12 — Export, Serialization, and a Capstone Dashboard Figure

## Getting figures out of the notebook

| Target | Method | Notes |
|---|---|---|
| Interactive HTML | `fig.write_html(path)` / `pio.to_html(fig)` | dependency-free; `include_plotlyjs="cdn"` shrinks files |
| JSON spec | `fig.to_json()` / `fig.write_json()` / `fig.to_dict()` | round-trips through `pio.from_json` |
| Static PNG/SVG/PDF | `fig.write_image(...)` | needs `pip install kaleido` (and pandas for some inputs) |
| Embed in web pages | `pio.to_html(fig, full_html=False)` | returns a snippet with `<div>` and `<script>` |
| Notebook re-display | end the cell with `fig` | renderer chosen by the frontend |

## HTML export options worth knowing

- `include_plotlyjs` — embed the whole JS library (`True`), reference it (`"cdn"`), or assume the page already has it (`False`).
- `full_html=False` — emit just the figure markup for embedding inside your own page.
- `config=` — mode bar / toolbar options from Lesson 11.
- `default_width`/`default_height` and `div_id` for stable selectors.

```python
from pathlib import Path

import pandas as pd
import plotly
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots

OUT = Path("output") if Path("output").is_dir() else Path("../output")
DATA = Path("data") if Path("data").is_dir() else Path("../data")
OUT.mkdir(exist_ok=True)

tips = px.data.tips()
fig = px.scatter(tips, x="total_bill", y="tip", color="day")

fig.write_html(OUT / "lesson12_full.html")                    # self-contained
fig.write_html(OUT / "lesson12_cdn.html", include_plotlyjs="cdn")   # small file, needs internet
snippet = pio.to_html(fig, full_html=False, include_plotlyjs="cdn")
print(len(snippet), "chars of embeddable snippet")
```

## JSON round-trip

Figures are data, so they serialize exactly and survive transport across processes/languages.

```python
payload = fig.to_json()
restored = pio.from_json(payload)

# Key-by-key JSON comparison (key order can differ between serialisation passes)
import json

same_spec = json.loads(restored.to_json()) == json.loads(fig.to_json())
print("trace/layout structure preserved:", same_spec)

fig.write_json(OUT / "lesson12_spec.json")
reloaded = pio.read_json(OUT / "lesson12_spec.json")
print("round-trip trace count:", len(reloaded.data))
```

## Static export with kaleido (optional dependency)

PNG/SVG/PDF export routes through kaleido. If it is not installed, skip this cell — everything else in the course stays dependency-free.

```python
# skip-verify: requires optional kaleido
try:
    fig.write_image(OUT / "lesson12_static.png", width=900, height=550, scale=2)
    print("wrote PNG via kaleido")
except Exception as exc:  # noqa: BLE001
    print("static export unavailable:", exc)
```

## Capstone: a one-file analytical dashboard

Goal: consolidate the whole course on one real workflow, in a Nepali retail context — revenue in NPR, months on the Bikram Sambat calendar (`Baisakh`…`Chaitra`), regions as Nepal's seven provinces, and festival-driven seasonality already baked into the numbers (Dashain spikes in `Ashwin`, Tihar in `Kartik`, monsoon softness in `Ashadh`–`Shrawan`).

1. Load a CSV from disk (`data/sales.csv`).
2. Aggregate with pandas, ordering months with an ordered categorical.
3. Compose a four-panel subplot grid mixing bar, scatter, donut, and heatmap traces.
4. Apply a house template, annotations, and a unified hover.
5. Export an interactive HTML artefact.

Load and inspect the dataset first:

```python
SALES = DATA / "sales.csv"
sales = pd.read_csv(SALES)

NEPALI_MONTHS = [
    "Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
    "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra",
]
sales["month"] = pd.Categorical(sales["month"], categories=NEPALI_MONTHS, ordered=True)
sales.head()
```

```python
sales.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
```

Build the dashboard figure:

```python
HOUSE = {
    "template": "plotly_white",
    "font": {"family": "Arial", "size": 13},
    "colorway": ["#264653", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"],
    "margin": {"l": 60, "r": 30, "t": 80, "b": 55},
}

# Panel 1 inputs: revenue trend by province (long form for legend splitting)
trend = (
    sales.groupby(["month", "region"], observed=True)["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

# Panel 2 inputs: units by category
category = sales.groupby("category", as_index=False)["units"].sum().sort_values("units")

# Panel 3 inputs: revenue share by province
region = sales.groupby("region", as_index=False)["revenue"].sum()

# Panel 4 inputs: category x month revenue pivot
pivot = sales.pivot_table(index="category", columns="month", values="revenue", aggfunc="sum", observed=True)

dash = make_subplots(
    rows=2,
    cols=2,
    specs=[[{"type": "xy"}, {"type": "xy"}], [{"type": "domain"}, {"type": "xy"}]],
    subplot_titles=("Revenue trend by province (NPR)", "Units by category", "Revenue share by province", "Category × Nepali month heatmap"),
)

for prov, subset in trend.groupby("region", observed=True):
    dash.add_trace(
        go.Scatter(x=subset["month"].astype(str), y=subset["revenue"], mode="lines+markers", name=prov),
        row=1, col=1,
    )

dash.add_trace(go.Bar(x=category["category"], y=category["units"], marker_color="#2a9d8f", name="units"), row=1, col=2)
dash.add_trace(go.Pie(labels=region["region"], values=region["revenue"], hole=0.4, name="share"), row=2, col=1)
dash.add_trace(go.Heatmap(z=pivot.to_numpy(), x=[str(c) for c in pivot.columns], y=pivot.index.to_numpy().astype(str), colorscale="Teal", name="heat"), row=2, col=2)

dash.update_layout(
    height=780,
    title={"text": "Nepal sales dashboard — Plotly capstone", "x": 0.02, "font": {"size": 22}},
    legend={"orientation": "h", "y": 1.08, "x": 0.6},
    hovermode="x unified",
    template=HOUSE["template"],
    font=HOUSE["font"],
    colorway=HOUSE["colorway"],
    margin=HOUSE["margin"],
)
dash.update_annotations(font_size=13)
dash.add_annotation(
    xref="paper", yref="paper", x=1, y=-0.16,
    text="Source: data/sales.csv · Nepali months, NPR revenue · built with Plotly " + plotly.__version__,
    showarrow=False, font={"size": 11, "color": "gray"},
)
dash
```

Add a dropdown that highlights one province in panel 1 without rebuilding the figure:

```python
province_names = sorted(trend["region"].unique())
fixed_panel_traces = ("units", "share", "heat")
buttons = [
    {
        "method": "restyle",
        "label": prov,
        "args": [
            {
                "visible": [
                    (tr.name == prov) or (tr.name in fixed_panel_traces)
                    for tr in dash.data
                ]
            }
        ],
    }
    for prov in province_names
]
buttons.append({"method": "restyle", "label": "All provinces", "args": [{"visible": [True] * len(dash.data)}]})

dash.update_layout(
    updatemenus=[{"buttons": buttons, "direction": "down", "x": 1.0, "xanchor": "right", "y": 1.15, "yanchor": "top"}]
)
dash
```

Export the artefact and its spec:

```python
dash.write_html(OUT / "capstone_dashboard.html", include_plotlyjs="cdn", config={"displaylogo": False})
dash.write_json(OUT / "capstone_spec.json")
print("dashboard written to", (OUT / "capstone_dashboard.html").resolve())
```

## Where to go next

- **Dash** (`pip install dash`) turns figures into reactive web apps: callbacks respond to click/drag events and restyle figures server-side.
- **`plotly.figure_factory`** for annotated distplots and dendrograms.
- **JupyterDash / Dash Cytoscape** when figures become components of larger tools.
- Register a personal template in `pio.templates` so every figure ships with your house style by default.
