# Plotly Mastery — A Structured, Notebook-First Study Course

> **Goal:** learn Plotly for Python deeply and practically — short theory in every markdown cell, runnable examples in every code cell, ending in a themed, interactive dashboard you export yourself.
>
> **Verified:** every code cell in every notebook is executed headlessly before shipping. `plotly 5.17` · `pandas 2.0.3` · `numpy 1.24.3` · `Python 3.11`.

---

## Table of Contents

1. [What this repo is](#1-what-this-repo-is)
2. [How the course is structured](#2-how-the-course-is-structured)
3. [Curriculum at a glance](#3-curriculum-at-a-glance)
4. [Lesson-by-lesson syllabus](#4-lesson-by-lesson-syllabus)
5. [Repository layout](#5-repository-layout)
6. [Getting started](#6-getting-started)
7. [Authoring workflow: lessons → notebooks → verification](#7-authoring-workflow-lessons--notebooks--verification)
8. [Datasets used](#8-datasets-used)
9. [Conventions and coding rules](#9-conventions-and-coding-rules)
10. [Exported artefacts in `output/`](#10-exported-artefacts-in-output)
11. [Knowledge map: question → chart](#11-knowledge-map-question--chart)
12. [Troubleshooting and gotchas](#12-troubleshooting-and-gotchas)
13. [Roadmap after lesson 12](#13-roadmap-after-lesson-12)

---

## 1. What this repo is

A **self-contained course** on Plotly, organised as twelve notebooks that grow from figure internals to a finished analytical dashboard:

- **Theory first, always short.** Every concept gets a compact markdown cell — what the chart is for, which knobs matter, and which trap to avoid — never a documentation dump.
- **One idea per code cell.** Each example runs standalone within its notebook, ends with `fig` to display the chart, and prints nothing noisy.
- **Two APIs taught side by side.** Plotly Express (`px`) for the 90% fast path, Graph Objects (`go`) for everything px cannot express — and how to start with `px`, then refine with `go` on the *same* figure.
- **Reproducible by construction.** Notebooks are generated from markdown sources by a build script, then executed cell-by-cell by a verification script. Nothing ships unexecuted.
- **Offline-friendly.** Datasets are either bundled with Plotly (`tips`, `iris`, `gapminder`, `stocks`, `medals`) or a local CSV in `data/`. Maps use built-in geometry and token-free tiles — no API keys, no internet needed to run the course.

---

## 2. How the course is structured

The twelve lessons follow one deliberate arc: **internals → chart families → composition → polish → interactivity → delivery**.

```
                        ┌─────────────────────────────────────────────┐
                        │             THE LEARNING PATH                │
                        └─────────────────────────────────────────────┘

 FOUNDATIONS                CHART FAMILIES              CRAFT              DELIVERY
┌──────────────┐   ┌──────────────────────────┐   ┌───────────────┐   ┌───────────────┐
│ 01 Internals │   │ 02 Basic  (scatter/line/  │   │ 09 Subplots   │   │ 12 Export &   │
│    px vs go  │──▶│           bar/area/pie)   │──▶│ 10 Styling    │──▶│    Capstone   │
│    anatomy   │   │ 03 Statistical (hist/box/ │   │ 11 Interact.  │   │  HTML + JSON  │
│    debugging │   │    violin/ecdf/strip)    │   │    hover/UI  │   │  dashboard    │
└──────────────┘   │ 04 Hierarchy (sunburst/  │   └───────────────┘   └───────────────┘
                   │    treemap/icicle)        │
                   │ 05 Flow (waterfall/       │            ▲
                   │    funnel/sankey)         │            │
                   │ 06 Heatmaps & density     │   every lesson: theory cell(s) + code cell(s)
                   │ 07 3D (surface/mesh)      │   + a "Recap" cell of distilled takeaways
                   │ 08 Maps (geo/choropleth/  │
                   │    mapbox)                │
                   └──────────────────────────┘
```

Each notebook uses the same internal rhythm, so your reading habit transfers lesson to lesson:

```
┌ markdown ─ concept + when to use it + the knobs that matter ┐
├ code     ─ minimal runnable example            ┐ display    │
├ code     ─ a variation on the same idea         │ by ending  │
├ ...                                        cell │ with `fig` │
└ markdown ─ Recap: 4–6 distilled takeaway bullets┘            │
```

---

## 3. Curriculum at a glance

| # | Notebook | Theme | Core APIs introduced | Code cells |
|---:|---|---|---|---:|
| 01 | `01_intro_architecture.ipynb` | Foundations | `go.Figure`, `update_layout/traces/xaxes/yaxes`, `pio.renderers`, `write_html/json` | 7 |
| 02 | `02_basic_charts.ipynb` | Chart families | `px.scatter/line/bar/area/pie`, `barmode`, `error_y` | 12 |
| 03 | `03_statistical_charts.ipynb` | Chart families | `px.histogram/ecdf/box/violin/strip`, `marginal=`, `go.Violin(side=)` | 7 |
| 04 | `04_hierarchy_part_to_whole.ipynb` | Chart families | `px.sunburst/treemap/icicle(path, values)`, `ids/parents` traces | 5 |
| 05 | `05_flow_and_composition.ipynb` | Chart families | `go.Waterfall(measure)`, `px.funnel`, `go.Sankey`, `px.parallel_*` | 5 |
| 06 | `06_heatmaps_density.ipynb` | Chart families | `go.Heatmap`, `px.imshow`, `px.density_heatmap/contour`, `go.Contour` | 6 |
| 07 | `07_3d_charts.ipynb` | Chart families | `go.Scatter3d/Surface/Mesh3d(i,j,k)`, `scene`, `surfacecolor` | 6 |
| 08 | `08_maps.ipynb` | Chart families | `px.scatter_geo/choropleth`, `locationmode`, `*_mapbox`, `geo`/`mapbox` layout | 6 |
| 09 | `09_subplots_multiple_axes.ipynb` | Composition | `make_subplots(specs)`, `row=/col=`, shared axes, secondary y, `yaxis2` | 5 |
| 10 | `10_styling_and_theming.ipynb` | Polish | `pio.templates`, colour sequences/scales, legend groups, shapes/annotations | 11 |
| 11 | `11_interactivity.ipynb` | Polish | `hovertemplate/customdata`, `hovermode`, `updatemenus`, frames/sliders, `config` | 9 |
| 12 | `12_export_and_capstone.ipynb` | Delivery | `to_html/write_json/from_json`, kaleido export, full dashboard build | 8 |

**Total: 12 notebooks · 87 executed code cells · every one verified green.**

---

## 4. Lesson-by-lesson syllabus

### 01 — Plotly internals: architecture of a figure
What Plotly is (a Python builder of JSON consumed by plotly.js), why figures are just data, and the debugging habit that pays forever: `print(fig)`. The same chart built with `px` and with explicit `go` traces; the `update_layout / update_traces / update_axes` mutation triad; renderers and how HTML/JSON export work.

### 02 — Basic charts
Scatter modes and bubble encodings; line charts from **wide** (`y=[cols]`) and **tidy** (`color=...`) inputs; every `barmode` (`group`, `stack`, `relative`, `overlay`); aggregating before plotting; `error_y` whiskers; stacked and percent-normalised area; donut pie with `hole`/`pull`.

### 03 — Statistical charts
`histnorm` and overlay strategies instead of chasing bin counts; ECDF for percentile questions; boxes, notches, and outlier strategies; the split-violin pattern with `go.Violin(side=...)`; strips for individual points; marginal subplots attached to scatter/histogram figures.

### 04 — Hierarchy and part-to-whole
One tidy interface (`path=[...]`, `values=`) driving three visualisations — sunburst (rings), treemap (nested rectangles), icicle (linear bands) — plus `branchvalues="total"` semantics and the explicit `ids`/`parents` trace form for node-shaped data. Colour encodes a second metric on the same tree.

### 05 — Flow and composition
Waterfall bridges driven by the `measure` array; funnels for ordered attrition; Sankey diagrams from aligned node/link arrays; parallel categories and parallel coordinates for multivariate structure.

### 06 — 2D intensity
Raw-matrix heatmaps with `go.Heatmap`; `px.imshow` for pivots, correlation matrices (`text_auto`), and images; 2D density binning and contours; explicit `go.Contour` level control; honest colour scales via `zmin/zmax/midpoint`.

### 07 — 3D charts
Point clouds and parametric curves with `Scatter3d`; surfaces over grids; `surfacecolor` for a fourth variable independent of height; `Mesh3d` from explicit vertices and triangle indices; scene styling including `aspectmode="data"` and camera placement.

### 08 — Geographic charts
The three interfaces — `scatter_geo`, choropleth, Mapbox traces — and when each wins; ISO-3 country codes and `locationmode="USA-states"` built-in geometry (no GeoJSON downloads); projections and `layout.geo` styling; token-free OpenStreetMap tiles; animating maps with `animation_frame`.

### 09 — Subplots, multiple axes, combined figures
Allocating grids with `make_subplots`; shared axes for linked zoom; mixed-type grids via `specs` (`"xy"` / `"domain"` / `"scene"` / `"mapbox"`); `colspan`/`rowspan` spanning; secondary y axes and helper `yaxis2` overlays; the distinction between *subplots* (separate axes) and *overlays* (many traces on shared axes).

### 10 — Styling and theming
The top-down styling cascade (template → layout → trace → annotation); template gallery and switching; discrete sequences vs continuous scales with pinned midpoints; full layout control (title, fonts, margins, backgrounds); axis dicts (`range`, `type`, `dtick`, `tickformat`, `categoryorder`); legend placement, grouping, and ranking; shapes, annotations, and the `add_vline/hline/vrect` helpers; a reusable house-style dictionary.

### 11 — Interactivity
Hover tooltips from `hover_data`/`labels` up to `hovertemplate` + `customdata`; `hovermode="x unified"`; dropdown and button menus using `restyle` (trace properties) vs `relayout` (layout properties), built on the pre-loaded-traces visibility pattern; animation both the px way (`animation_frame`, fixed axis ranges) and by hand (`go.Frame` lists + sliders); the `config` dict for mode-bar control.

### 12 — Export and the capstone
The export matrix (HTML, JSON snippet/full document, static images) with `include_plotlyjs` trade-offs and an exact JSON round-trip; then the capstone workflow in a **Nepali retail context** (NPR revenue, Bikram Sambat months, seven provinces): load `data/sales.csv` → pandas aggregation with an ordered Nepali-month categorical → a four-panel mixed-type subplot dashboard with house template, annotation, unified hover, and a province dropdown → exported interactive HTML plus its saved spec.

---

## 5. Repository layout

```
Plotly/
│
├── README.md                ← you are here: course index and operating manual
│
├── lessons/                 ← SOURCE OF TRUTH: markdown course files
│   ├── 01_intro_architecture.md        (theory prose + ```python examples)
│   ├── 02_basic_charts.md              ...
│   ├── ...                             edit here to change any lesson
│   └── 12_export_and_capstone.md
│
├── notebooks/               ← GENERATED study artefacts: run/open these
│   ├── 01_intro_architecture.ipynb
│   ├── ...
│   └── 12_export_and_capstone.ipynb
│
├── data/
│   └── sales.csv            ← Nepali retail dataset: 252 rows = 12 BS months × 7 provinces × 3 categories
│
├── output/                  ← lesson exports (gitignored, regenerated on demand)
│   ├── capstone_dashboard.html      ← the finished capstone artefact
│   ├── capstone_spec.json           ← its exact figure JSON
│   └── lesson*.html / *.json        ← per-lesson export demos
│
├── scripts/
│   ├── make_sales_data.py   ← regenerates data/sales.csv (Nepali context, seeded)
│   ├── build_notebooks.py   ← lessons/*.md  ➜  notebooks/*.ipynb
│   └── verify_notebooks.py  ← executes every code cell headlessly
│
└── .gitignore               ← ignores output/, __pycache__/, .ipynb_checkpoints/
```

---

## 6. Getting started

### Prerequisites

| Requirement | Version used here | Notes |
|---|---|---|
| Python | 3.11.9 | 3.9+ works |
| plotly | 5.17.0 | all examples target 5.x |
| pandas | 2.0.3 | aggregation examples use 2.x semantics |
| numpy | 1.24.3 | grids and surfaces |
| nbformat | 5.10.4 | build/verify scripts only |
| kaleido *(optional)* | — | static PNG/SVG/PDF export in lesson 12 |
| dash *(optional)* | — | the follow-on track after lesson 12 |

### Open and study (no build needed)

```powershell
# from d:\PythonLibrary\Plotly
jupyter lab notebooks\01_intro_architecture.ipynb   # or VS Code / Jupyter Notebook
```

Then simply run the cells top to bottom. Paths resolve whether the kernel's working directory is `notebooks/` or the repo root.

### Rebuild notebooks after editing lessons

```powershell
python scripts\build_notebooks.py
```

### Regenerate the Nepali sales dataset

```powershell
python scripts\make_sales_data.py    # seeded: same 252 rows every run
```

### Prove every example still runs

```powershell
python scripts\verify_notebooks.py
```

Expected tail of output:

```
OK 12_export_and_capstone.ipynb (0.3s)
all notebooks verified
```

---

## 7. Authoring workflow: lessons → notebooks → verification

```
┌─────────────────┐      ┌──────────────────────┐      ┌───────────────────────────┐
│  lessons/*.md    │      │  scripts/             │      │  scripts/                  │
│                 │      │  build_notebooks.py    │      │  verify_notebooks.py      │
│  # headings  ──┼─────▶│  markdown ➜ md cells   │─────▶│  exec() every code cell   │
│  prose       ───┼─────▶│  ```python ➜ code     │      │  in a fresh namespace     │
│  ```python   ──┼─┘    │  <!--split--> ➜ new   │      │  per notebook             │
│  blocks       ──┘      │  markdown cell         │      │  skip `# skip-verify`     │
└─────────────────┘      └──────────────────────┘      └─────────────┬─────────────┘
                                                                      │
                       ┌────────────────────────────┐                 ▼
                       │  notebooks/*.ipynb          │◀── FAIL = fix lesson source ──┐
                       │  (studied, committed,       │        and rebuild           │
                       │   never hand-edited)        │──────────────────────────────┘
                       └────────────────────────────┘        PASS = ship
```

Three rules keep this loop clean:

1. **Edit `lessons/`, never `notebooks/`.** Generated files are rebuildable artefacts.
2. **A cell must be self-contained enough to run in notebook order**, and prints must be meaningful (shapes, counts, paths), not chatter.
3. **Optional-dependency cells carry `# skip-verify`** and a try/except, so the suite stays green on a bare environment (the only such cell is the kaleido PNG export).

---

## 8. Datasets used

| Dataset | Source | Shape / key columns | Used in |
|---|---|---|---|
| `tips` | bundled with plotly | 244 rows · `total_bill, tip, sex, smoker, day, time, size` | lessons 01–03, 06, 09–11 |
| `iris` | bundled | 150 rows · 4 measurements + `species` | lessons 05, 07 |
| `gapminder` | bundled | country/year panels · `lifeExp, pop, gdpPercap, iso_alpha` | lessons 04, 08, 11 |
| `stocks` | bundled | tidy dates, one price column per ticker | lessons 09, 11 |
| `medals_long` | bundled | nation / medal / count | lesson 02 |
| `sales.csv` | `scripts/make_sales_data.py` (this repo, seeded RNG) | 252 rows · Nepali context, see schema below | lesson 12 (capstone) |

**`data/sales.csv` schema — Nepali retail context**

| Column | Type | Description |
|---|---|---|
| `month` | category | Bikram Sambat month name, one of `Baisakh, Jestha, Ashadh, Shrawan, Bhadra, Ashwin, Kartik, Mangsir, Poush, Magh, Falgun, Chaitra` |
| `region` | category | Nepali province: `Koshi, Madhesh, Bagmati, Gandaki, Lumbini, Karnali, Sudurpashchim` |
| `category` | category | `Electronics`, `Clothing`, `Home` |
| `revenue` | integer | monthly revenue in **NPR**, rounded to the nearest '000 |
| `units` | integer | units sold for that province/category |

Baked-in realism, so the capstone charts *tell a story*: Dashain drives an `Ashwin` revenue peak (~1.35×), Tihar follows in `Kartik` (~1.28×), the monsoon softens `Ashadh`–`Shrawan`, and Bagmati (Kathmandu valley) carries the largest provincial weight (~1.30×). Regenerate the file any time with `python scripts\make_sales_data.py`.

---

## 9. Conventions and coding rules

| Convention | Rationale |
|---|---|
| End code cells with a bare `fig` | notebook-native display; avoids renderer side effects like `fig.show()` opening a browser |
| Paths resolve against either `notebooks/` or repo root | `Path("output") if Path("output").is_dir() else Path("../output")` pattern — cells run from Jupyter *and* from the verify script |
| Aggregate with pandas, then plot | keeps chart code declarative; the capstone models this explicitly |
| Prefer dict-style updates (`update_layout(scene={...})`) | matches the JSON spec you see in `print(fig)`, so debugging and styling speak the same language |
| `px` first, refine with `go` | same figure object, so no rewrite is ever needed |
| Axis ranges are pinned for animation and comparison frames | unpinned axes rescale per frame and destroy comparability |
| Colour scales always stated (`colorscale`, `zmin/zmax`, midpoint) | unstated scales silently distort comparisons across figures |

---

## 10. Exported artefacts in `output/`

| File | Produced by | What it demonstrates |
|---|---|---|
| `capstone_dashboard.html` | lesson 12 | themed 4-panel Nepal sales dashboard with province dropdown, CDN-loaded plotly.js |
| `capstone_spec.json` | lesson 12 | the dashboard's exact figure JSON (round-trippable) |
| `lesson01_scatter.html` / `.json` | lesson 01 | first self-contained HTML export + JSON spec |
| `lesson11_slider.html` | lesson 11 | hand-built frames with slider + custom mode-bar config |
| `lesson12_full.html` | lesson 12 | fully embedded plotly.js (largest file, works offline) |
| `lesson12_cdn.html` | lesson 12 | `include_plotlyjs="cdn"` variant (tiny file, needs internet) |
| `lesson12_spec.json` | lesson 12 | JSON read → rebuild → identical-spec round-trip |

All of `output/` is gitignored; delete it and re-run the lessons to regenerate everything.

---

## 11. Knowledge map: question → chart

Use this as a mental index long after finishing the course:

| Your question | Reach for | Lesson |
|---|---|---|
| How do two numeric variables relate? | `px.scatter` (+ size/symbol encodings) | 02 |
| How does a value move through time/order? | `px.line` (wide or tidy) | 02 |
| How do categories compare on one measure? | `px.bar` + `barmode` | 02 |
| How is one numeric variable distributed? | `px.histogram` + `histnorm` | 03 |
| What fraction falls below x? | `px.ecdf` | 03 |
| Where are the quartiles/outliers per group? | `px.box` | 03 |
| What is each group's distribution shape? | `px.violin` / split `go.Violin` | 03 |
| How does a total decompose, level by level? | sunburst / treemap / icicle | 04 |
| How does an opening value become a closing one? | `go.Waterfall` | 05 |
| Where does a process lose its volume? | `px.funnel` | 05 |
| How does volume flow between stages? | `go.Sankey` | 05 |
| How do rows compare across many numeric axes? | `px.parallel_coordinates` | 05 |
| How do category combinations co-occur? | `px.parallel_categories` | 05 |
| What is the intensity of a matrix/pivot? | `go.Heatmap` / `px.imshow` | 06 |
| Where do thousands of points concentrate? | `px.density_heatmap/contour` | 06 |
| What does a surface/field look like? | `go.Surface` / `go.Contour` / 3D traces | 06–07 |
| How do values vary across geography? | `px.scatter_geo` / choropleth / `*_mapbox` | 08 |
| How do I show several charts as one figure? | `make_subplots` (+ mixed `specs`) | 09 |
| How do I retheme everything at once? | `template` + house-style dict | 10 |
| How do I customise tooltips? | `hovertemplate` + `customdata` | 11 |
| How do I add buttons/dropdowns/sliders? | `updatemenus`, frames | 11 |
| How do I animate over a data column? | `animation_frame` | 11 |
| How do I ship a figure to others? | `write_html` / `write_json` / kaleido | 12 |

---

## 12. Troubleshooting and gotchas

Each of these bit during the build of this course and is now encoded into a lesson:

| Symptom / trap | Cause | Fix (as taught in) |
|---|---|---|
| `ValueError: math domain error` from `px` | `log_x=True` with `range_x=[0, ...]` → log10(0) | start logged ranges above 0 (lesson 11) |
| `ValueError` on assigning `df.columns` after groupby | `reset_index()` inserts an extra `index` column | use named aggregation without `reset_index` (lesson 02) |
| Choropleth rejects `locationmode` | correct enum value is `"USA-states"`, not `"USA states"` | lesson 08 |
| `TypeError: unexpected keyword 'marginal'` | only scatter/histogram-family px calls take `marginal` | lesson 06 |
| Sunburst renders nonsense values | parents/children totals inconsistent | `branchvalues="total"` with parent ≥ Σ children (lesson 04) |
| Figures render blank in a plain script | no renderer chosen | `fig.write_html(...)` or set `pio.renderers.default` (lesson 01) |
| Static export fails | kaleido not installed | `pip install kaleido`; cell is try/except-guarded (lesson 12) |
| `fig == fig2` raises / returns odd results | figures compare as dicts with arrays | compare `to_json()` / parsed JSON instead (lesson 12) |
| Mapbox asks for a token | non-free tile styles | use `mapbox_style="open-street-map"` (lesson 08) |

---

## 13. Roadmap after lesson 12

| Next step | Install | Where it takes you |
|---|---|---|
| Static image pipelines | `pip install kaleido` | PNG/SVG/PDF export at controlled size and scale (revisit lesson 12's tagged cell) |
| Reactive web apps | `pip install dash` | server-side callbacks: click/drag selection events, restyling figures from widgets |
| Larger data | consider `plotly-resampler` | downsampling traces for millions of points |
| Statmodel-backed fits | `pip install statsmodels` | `trendline="ols"/"lowess"` in px scatter |
| Vector graphics for publication | kaleido SVG export | embedding figures in papers/slides |

**Suggested study cadence:** one lesson per sitting; before starting the next, rebuild that lesson's final figure from memory in a scratch notebook. The capstone in lesson 12 is the checkpoint — if you can rebuild its four-panel dashboard without looking, the course has done its job.
