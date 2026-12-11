# Lesson 01 — Plotly Internals: Architecture of a Figure

## What Plotly is

Plotly is a Python library for **interactive, browser-rendered charts**. The Python package builds a JSON description of a figure and ships it to **plotly.js**, which draws it with SVG/WebGL and wires up the interactivity: hover tooltips, zoom, pan, box select, legend toggling.

Two consequences of that design are worth memorising:

1. Everything Plotly figures are just structured data (`dict`/`list`/`str`/`number`). You can inspect, serialize, and hand-edit them.
2. Interactivity comes for free from the renderer. Your Python code only *describes* the chart; it never draws it.

## The two APIs you will use constantly

| API | Import | Style | Use it for |
|---|---|---|---|
| **Plotly Express** (`px`) | `import plotly.express as px` | one function per chart, takes a tidy DataFrame | 90% of everyday charts, fast exploration |
| **Graph Objects** (`go`) | `import plotly.graph_objects as go` | explicit traces, figure building | fine control, subplot grids, chart types px does not wrap |

Rule of thumb: start with `px`. When you need something px cannot express, keep the px figure and refine it with `go` methods — px figures are plain `go.Figure` objects underneath.

## Anatomy of a figure

A figure has two big parts:

- **`data`** — a list of **traces**. A trace is one dataset-plus-chart-type (one scatter series, one bar set, one pie). A figure can hold many traces of mixed types.
- **`layout`** — everything that is not data: title, axis configuration, legend, annotations, template (theme), buttons, sliders.

```python
import plotly.express as px
import plotly.graph_objects as go

tips = px.data.tips()          # tidy dataset bundled with plotly, offline
tips.head()
```

## The same figure built both ways

Watch how px hides the trace/layout plumbing and `go` exposes all of it.

```python
# Plotly Express: one line, sensible defaults for colors, labels, hover
fig_px = px.scatter(
    tips,
    x="total_bill",
    y="tip",
    color="day",          # each category becomes its own trace + legend entry
    size="size",          # bubble size encodes the party size column
    hover_name="sex",
    title="Plotly Express: one call",
)
fig_px
```

```python
# Graph Objects: build the same chart trace by trace
days = ["Thur", "Fri", "Sat", "Sun"]
go_traces = []
for day in days:                       # one trace per day, like px does
    subset = tips[tips["day"] == day]
    go_traces.append(
        go.Scatter(
            x=subset["total_bill"],
            y=subset["tip"],
            mode="markers",
            name=day,
            marker={"size": subset["size"] * 3, "sizemode": "area"},
            text=subset["sex"],
        )
    )

fig_go = go.Figure(data=go_traces)
fig_go.update_layout(title="Graph Objects: explicit traces")
fig_go
```

## A figure is a dict — prove it

This is the single most useful debugging habit in Plotly: print the figure and read the JSON.

```python
fig = px.scatter(tips, x="total_bill", y="tip", color="time")

fig_dict = fig.to_dict()        # full JSON-compatible description
print("keys:", list(fig_dict))
print("trace types:", [trace["type"] for trace in fig_dict["data"]])
print("layout title:", fig_dict["layout"].get("title"))
print()
print(fig)                       # __repr__ prints the readable JSON tree
```

## The update methods you will use every day

`go.Figure` exposes three chained mutators:

- `update_layout(...)` — title, axes, legend, template, margins.
- `update_traces(...)` — patch every trace (marker style, hovertemplate...).
- `update_xaxes(...)` / `update_yaxes(...)` — axis-specific settings.

Because px figures are real `go.Figure`s, you can refine a px chart immediately:

```python
fig = px.scatter(tips, x="total_bill", y="tip", color="day")

fig.update_layout(
    title="Tips vs bill, restyled",
    template="plotly_white",
    font={"family": "Arial", "size": 14},
)
fig.update_traces(marker={"opacity": 0.7, "line": {"width": 1, "color": "white"}})
fig.update_xaxes(title="Total bill ($)", range=[0, 60])
fig.update_yaxes(title="Tip ($)")
fig
```

## Renderers: how a figure actually reaches your eyes

Plotly picks a renderer from the environment: the notebook display (used here when a cell ends with `fig`), `fig.show()` in a script, or a static export. `plotly.io` (`pio`) is the low-level IO module behind all of it.

```python
import plotly.io as pio

print(sorted(pio.renderers))     # renderers available on this machine
```

## Persisting a figure

Static formats (PNG/SVG/PDF) need the optional `kaleido` engine; HTML needs nothing extra and stays fully interactive.

```python
from pathlib import Path

# Works both when the notebook runs from notebooks/ and from the repo root
out = Path("output") if Path("output").is_dir() else Path("../output")
out.mkdir(exist_ok=True)

fig.write_html(out / "lesson01_scatter.html")   # interactive, self-contained
fig.write_json(out / "lesson01_scatter.json")   # exact JSON spec
print("saved to", out.resolve())
```

## Recap

- Figure = `data` (list of traces) + `layout` (everything else).
- `px` for speed, `go` for control; px figures are go figures.
- `print(fig)` to debug; `update_layout / update_traces / update_axes` to restyle.
- `plotly.io` handles renderers and serialization; HTML is the dependency-free export.
