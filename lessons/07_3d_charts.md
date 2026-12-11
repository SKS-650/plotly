# Lesson 07 — 3D Charts: Scatter, Line, Surface, Mesh

## 3D in Plotly

Every 3D trace replaces `x`/`y` with `x`/`y`/`z` and lives inside a `scene`: a 3D axis triplet with its own camera, aspect ratio, and hover behaviour. Rotate by dragging, zoom with the scroll wheel, and reset the camera from the mode bar.

Available traces:

- `go.Scatter3d` (`mode="markers"|"lines"` both work) and `go.Line3d`;
- `go.Surface` — a rectilinear z grid, with optional `surfacecolor`;
- `go.Mesh3d` — arbitrary vertices and faces (triangles via `i/j/k`);
- `go.Streamtube`, `go.Cone`, `go.Volume` — vector-field and volumetric specialists.

## Scatter3d: three numeric dimensions plus colour and size

```python
import plotly.express as px

iris = px.data.iris()

px.scatter_3d(
    iris,
    x="sepal_length",
    y="sepal_width",
    z="petal_length",
    color="species",
    size="petal_width",
    opacity=0.8,
    title="Iris measurements in 3D",
)
```

## Line3d: parametric curves

A helix parametrised by t; `line.width`/`color` style the tube of the curve.

```python
import numpy as np
import plotly.graph_objects as go

t = np.linspace(0, 8 * np.pi, 400)
x, y, z = np.cos(t), np.sin(t), t / (4 * np.pi)

fig = go.Figure(
    go.Scatter3d(
        x=x, y=y, z=z,
        mode="lines",
        line={"color": z, "width": 8, "colorscale": "Turbo"},
    )
)
fig.update_layout(title="Parametric helix, coloured along z")
fig
```

## Surface: z over a grid

`go.Surface` consumes a 2D z array plus 1D x/y coordinate vectors. `surfacecolor` decouples colour from height, which is the honest way to show a fourth variable.

```python
x = np.linspace(-3, 3, 80)
y = np.linspace(-3, 3, 80)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R) / (R + 1e-9)

fig = go.Figure(go.Surface(x=x, y=y, z=Z, colorscale="Cividis", colorbar={"title": "height"}))
fig.update_layout(title="Sombrero surface sin(r)/r")
fig
```

```python
# Fourth variable: colour by radial distance instead of height
fig2 = go.Figure(
    go.Surface(
        x=x, y=y, z=Z,
        surfacecolor=X * Y,             # independent of the geometry
        colorscale="RdBu",
        showscale=False,
    )
)
fig2.update_layout(title="Same geometry, coloured by x·y")
fig2
```

## Mesh3d: explicit vertices and triangle indices

A mesh needs vertex coordinates plus face indices (`i`, `j`, `k`) that each name one triangle. Below: a cube's eight corners and twelve triangles.

```python
v = np.array(
    [
        [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],
        [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1],
    ]
)
faces = [
    [0, 1, 2], [0, 2, 3],   # bottom
    [4, 6, 5], [4, 7, 6],   # top
    [0, 4, 5], [0, 5, 1],   # front
    [2, 6, 7], [2, 7, 3],   # back
    [1, 5, 6], [1, 6, 2],   # right
    [3, 7, 4], [3, 4, 0],   # left
]
i, j, k = np.array(faces).T

fig = go.Figure(
    go.Mesh3d(
        x=v[:, 0], y=v[:, 1], z=v[:, 2],
        i=i, j=j, k=k,
        color="steelblue",
        opacity=0.55,
        flatshading=True,
    )
)
fig.update_layout(title="Mesh3d cube from explicit triangles")
fig
```

## Styling the scene

The 3D equivalent of axis/layout styling lives under `scene`: axis titles/ranges/backgrounds, `aspectmode` (`"data"` prevents geometry distortion), and `camera` (`eye` sets azimuth/elevation/distance).

```python
fig.update_layout(
    scene={
        "xaxis": {"title": "x", "backgroundcolor": "white", "gridcolor": "#dddddd"},
        "yaxis": {"title": "y", "backgroundcolor": "white", "gridcolor": "#dddddd"},
        "zaxis": {"title": "z"},
        "aspectmode": "data",
        "camera": {"eye": {"x": 1.6, "y": 1.4, "z": 0.8}},
    },
    title="Cube with a styled scene",
)
fig
```

## Recap

- 3D traces share the x/y/z interface and are configured through `scene`.
- `Scatter3d` for point clouds and parametric curves; `Surface` for grid data; `Mesh3d` for explicit geometry.
- Use `surfacecolor` when colour means a fourth variable, not height.
- Set `aspectmode="data"` whenever true proportions matter.
