# Lesson 08 — Geographic Charts

## Plotly's three geographic interfaces

1. **`go.Scattergeo` / `px.scatter_geo`** — plot on a geographic (lon/lat) projection; no map tiles, instant, works offline.
2. **Choropleth (`go.Choropleth` / `px.choropleth`)** — colour regions (countries or US states) by value. Plotly can use its built-in geometry registry, so no GeoJSON download is needed for countries or `USA states`.
3. **Mapbox traces (`px.scatter_mapbox`, `px.choropleth_mapbox`, `px.line_mapbox`)** — tiled, street-level maps. Since plotly.js v2 the `"open-street-map"` style needs **no token**; satellite styles still require a Mapbox token.

Longitude goes on x, latitude on y — every geo trace takes `lon`/`lat`.

## Scattergeo: bubbles on a country outline

`px.scatter_geo` needs geographic identifiers or coordinates, plus size/color encodings; `projection="natural earth"` (and friends like `"orthographic"`, `"robinson"`) sets the map projection, and `scope` clips to a region. Gapminder carries ISO country codes rather than lon/lat, so `locations="iso_alpha"` is the right input — plotly resolves each country's geometry itself.

```python
import pandas as pd
import plotly.express as px

gapminder = px.data.gapminder()
year = gapminder["year"].max()
latest = gapminder[gapminder["year"] == year]

fig = px.scatter_geo(
    latest,
    locations="iso_alpha",
    size="pop",
    color="continent",
    hover_name="country",
    projection="natural earth",
    title=f"Bubble map of country populations ({year})",
)
fig
```

## Orthographic globe and scoped views

Changing projection/scope is pure layout: `geo` holds `projection`, `scope`, `showland`, `landcolor`, and coast/river styling.

```python
fig = px.scatter_geo(
    latest,
    locations="iso_alpha",
    size="pop",
    color="lifeExp",
    color_continuous_scale="Viridis",
    hover_name="country",
    projection="orthographic",
)
fig.update_layout(title="Orthographic globe, bubbles shaded by life expectancy")
fig.update_geos(showland=True, landcolor="wheat", showlakes=True, lakecolor="lightblue")
fig
```

## Choropleth: colouring regions by value

With `locationmode="USA-states"` and two-letter state codes, plotly uses built-in state geometry. For countries, pass ISO-3 codes and drop `locationmode`.

```python
state_values = {
    "CA": 5.2, "TX": 4.8, "NY": 6.1, "FL": 3.9, "IL": 4.4, "PA": 3.7,
    "OH": 3.3, "GA": 3.5, "NC": 3.1, "MI": 3.0, "WA": 5.0, "AZ": 3.6,
    "MA": 5.5, "CO": 4.6, "NJ": 5.1, "VA": 4.2, "MD": 4.9, "OR": 4.5,
}

states = pd.DataFrame(
    {"state": list(state_values), "value": list(state_values.values())}
)

fig = px.choropleth(
    states,
    locations="state",
    locationmode="USA-states",
    color="value",
    scope="usa",
    color_continuous_scale="Blues",
    labels={"value": "index"},
    title="Synthetic index by US state (built-in geometry)",
)
fig
```

## Choropleth over time with `animation_frame`

The same animation interface from Lesson 11 applies to maps; each frame re-colours the regions.

```python
europe = gapminder[gapminder["continent"] == "Europe"]

px.choropleth(
    europe,
    locations="iso_alpha",
    color="gdpPercap",
    hover_name="country",
    animation_frame="year",
    range_color=[0, 60000],
    color_continuous_scale="Plasma",
    title="European GDP per capita through time",
)
```

## Numeric lon/lat coordinates with `go.Scattergeo`

Country/state identifiers are one route; raw coordinates are the other. The same Nepali city frame built below feeds this section and the Mapbox one.

```python
import plotly.graph_objects as go
import pandas as pd

cities = pd.DataFrame(
    {
        "city": ["Kathmandu", "Pokhara", "Biratnagar", "Birgunj", "Butwal", "Dharan", "Nepalgunj"],
        "lat": [27.72, 28.21, 26.45, 27.01, 27.70, 26.81, 28.05],
        "lon": [85.32, 83.99, 87.27, 84.88, 83.45, 87.28, 81.62],
        "population_m": [1.50, 0.40, 0.30, 0.30, 0.15, 0.13, 0.12],
    }
)

fig = go.Figure(
    go.Scattergeo(
        lat=cities["lat"],
        lon=cities["lon"],
        text=cities["city"],
        mode="markers",
        marker={"size": 10, "color": "crimson"},
    )
)
fig.update_geos(scope="asia", showland=True, landcolor="wheat", showcountries=True)
fig.update_layout(title="Nepal's major cities from raw lat/lon on a scattergeo")
fig
```

## Mapbox: tiled street-level maps

`scatter_mapbox` centers/zooms from `center`/`zoom`; `size` is in pixels here (not bubble area). Any trace ending `_mapbox` also composes into one tile map via subplots of type `"mapbox"`.

```python
fig = px.scatter_mapbox(
    cities,
    lat="lat",
    lon="lon",
    size="population_m",
    hover_name="city",
    zoom=5.4,
    center={"lat": 28.1, "lon": 84.6},
    mapbox_style="open-street-map",
    title="Major Nepali cities on OpenStreetMap tiles",
)
fig.update_traces(marker={"sizemode": "area", "sizeref": 0.15})
fig
```

```python
# Routes on the same tile layer: go.Scattermapbox on a figure with its own mapbox axis
import plotly.graph_objects as go

fig2 = go.Figure(
    go.Scattermapbox(
        lat=cities["lat"],
        lon=cities["lon"],
        mode="markers+lines",
        marker={"size": 10},
        line={"width": 2, "color": "crimson"},
    )
)
fig2.update_layout(
    mapbox={"style": "open-street-map", "center": {"lat": 28.1, "lon": 84.6}, "zoom": 5.4},
    margin={"l": 0, "r": 0, "t": 40, "b": 0},
    title="A tour route connecting the cities, starting in Kathmandu",
)
fig2
```

## Recap

- No-token geographies: `scatter_geo`, `choropleth` (countries or USA states), `*_mapbox` with `mapbox_style="open-street-map"` — demonstrated from Kathmandu westwards.
- Geographies by identifier (`iso_alpha`, `locationmode`) or by raw numeric lon/lat columns.
- Countries by ISO-3 `locations`; US states by two-letter code plus `locationmode="USA-states"`.
- Projection/scope/land styling live in `layout.geo` (or `layout.mapbox` for tiles).
- `animation_frame` animates maps exactly like any other px chart.
