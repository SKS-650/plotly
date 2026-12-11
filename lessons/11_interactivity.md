# Lesson 11 — Interactivity: Hover, Buttons, Sliders, Animation

## Interactivity model

Plotly interactivity runs in the browser, driven by figure JSON — no callbacks, no server:

- **Hover** — `hovertemplate`/`customdata`/`hover_data` control tooltips.
- **Updatemenus (buttons/dropdowns)** — restyle or relayout the figure in place.
- **Sliders and animation frames** — step through data states.
- **Click/drag events** — available only in embedded contexts (Dash, FigureWidget); noted here for completeness.

## Hover basics

`hover_data` adds/removes columns from px tooltips; `labels` renames them. `fig.update_traces(hovertemplate=...)` gives exact control with `%{x}`, `%{y}`, `%{marker.size}`, and `<extra>` replacing the trace name box.

```python
import plotly.express as px

tips = px.data.tips()

fig = px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="day",
    size="size",
    hover_data={"sex": True, "smoker": True},
    labels={"total_bill": "Bill", "tip": "Tip", "size": "Party"},
    title="Rich hover tooltips",
)
fig
```

```python
fig.update_traces(hovertemplate="<b>Bill %{x:$,.2f}</b><br>Tip %{y:$,.2f}<br>Party %{marker.size}<extra>%{fullData.name}</extra>")
fig
```

## customdata: anything in the tooltip

`customdata` attaches arbitrary per-point arrays, referenced in hovertemplates as `%{customdata[i]}`.

```python
import plotly.graph_objects as go

fig = go.Figure(
    go.Scatter(
        x=tips["total_bill"],
        y=tips["tip"],
        mode="markers",
        customdata=tips[["day", "sex", "size"]].to_numpy(),
        hovertemplate=(
            "Table: %{customdata[0]} / %{customdata[1]}<br>"
            "Party of %{customdata[2]}<br>"
            "Bill %{x:$.2f}<extra></extra>"
        ),
    )
)
fig.update_layout(title="customdata-driven tooltip")
fig
```

```python
# Unified hover: one aligned tooltip across every trace at the same x
import pandas as pd

daily = tips.groupby("day", as_index=False).agg(bill=("total_bill", "mean"), tip=("tip", "mean"))

fig = go.Figure()
fig.add_bar(x=daily["day"], y=daily["bill"], name="mean bill")
fig.add_scatter(x=daily["day"], y=daily["tip"], name="mean tip", mode="markers+lines")
fig.update_layout(hovermode="x unified", title="Unified hover across traces")
fig
```

## Buttons and dropdowns (`updatemenus`)

Two action verbs:

- `restyle` — change trace properties (`.marker.color`, visibility), scoped by trace indices;
- `relayout` — change layout (axis ranges, titles).

`args` carries the payload. The classic pattern: add every trace up front, then toggle visibility so buttons only restyle what already exists in the JSON.

```python
stocks = px.data.stocks()

fig = go.Figure()
fig.add_scatter(x=stocks["date"], y=stocks["AAPL"], name="AAPL")
fig.add_scatter(x=stocks["date"], y=stocks["GOOG"], name="GOOG", visible=False)
fig.add_scatter(x=stocks["date"], y=stocks["AMZN"], name="AMZN", visible=False)

fig.update_layout(
    title="Dropdown: restyle visibility",
    updatemenus=[
        {
            "buttons": [
                {"method": "restyle", "label": "AAPL",
                 "args": [{"visible": [True, False, False]}]},
                {"method": "restyle", "label": "GOOG",
                 "args": [{"visible": [False, True, False]}]},
                {"method": "restyle", "label": "All",
                 "args": [{"visible": [True, True, True]}]},
            ],
            "direction": "down",
            "showactive": True,
        }
    ],
)
fig
```

```python
# relayout button: switch the y axis between linear and log scale
fig2 = px.scatter(tips, x="total_bill", y="tip")
fig2.update_layout(
    title="Toggle axis scale",
    updatemenus=[
        {
            "buttons": [
                {"method": "relayout", "label": "linear",
                 "args": [{"yaxis.type": "linear"}]},
                {"method": "relayout", "label": "log",
                 "args": [{"yaxis.type": "log"}]},
            ],
            "type": "buttons",
        }
    ],
)
fig2
```

## Animation frames and sliders

`go.Frame` holds one data state per step and a `layout.slider` steps through them; `animate` buttons (play/pause) drive transitions. px builds all of this automatically from `animation_frame` / `animation_group` / `range_x` / `range_y` — fixing axis ranges is what makes frames comparable.

```python
gapminder = px.data.gapminder()

px.scatter(
    gapminder,
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="continent",
    hover_name="country",
    animation_frame="year",
    animation_group="country",
    range_x=[200, 80000],
    range_y=[20, 90],
    log_x=True,
    size_max=55,
    title="The moving gapminder chart",
)
```

A logged x axis cannot start at zero — `range_x` must begin above 0, or plotly raises a domain error while computing the axis. That is the only trap in this cell.

```python
# Hand-built frames: animate a sine sweep via a slider
import numpy as np

phase_steps = np.linspace(0, 2 * np.pi, 13)
xs = np.linspace(0, 4 * np.pi, 200)

frames = [
    go.Frame(
        data=[go.Scatter(x=xs, y=np.sin(xs + p), mode="lines")],
        name=f"{i:02d}",
    )
    for i, p in enumerate(phase_steps)
]

fig3 = go.Figure(
    data=go.Scatter(x=xs, y=np.sin(xs), mode="lines"),
    frames=frames,
)
fig3.update_layout(
    title="Slider-driven phase sweep",
    xaxis={"range": [0, 4 * np.pi]},
    yaxis={"range": [-1.2, 1.2]},
)
fig3
```

## Config: the mode bar and beyond

The mode bar and static-image toolbar options live outside the figure — pass a `config` dict to `show()`/`write_html()`/`to_html()` rather than embedding them in layout.

```python
from pathlib import Path

out = Path("output") if Path("output").is_dir() else Path("../output")
out.mkdir(exist_ok=True)

config = {
    "displayModeBar": True,
    "modeBarButtonsToRemove": ["lasso2d", "select2d"],
    "toImageButtonOptions": {"format": "png", "scale": 2},
    "displaylogo": False,
}
fig3.write_html(out / "lesson11_slider.html", config=config, include_plotlyjs="cdn")
print("saved slider figure with custom mode bar config")
```

## Recap

- Tooltips: px `hover_data`/`labels`, or `hovertemplate` + `customdata` for full control; `hovermode="x unified"` aligns traces.
- Buttons restyle traces or relayout axes; pre-load traces and toggle `visible`.
- Animation: px `animation_frame` for data timelines, explicit `go.Frame` lists for custom state machines; always fix axis ranges.
- Toolbar/UI flags go in the `config` dict passed to the renderer/exporter.
