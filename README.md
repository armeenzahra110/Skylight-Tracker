# ✦ SkyLight Tracker

> *Estimate night sky quality based on light pollution — predict visible stars, generate stargazing reports, and explore how artificial lighting affects our view of the universe.*

[![CI](https://github.com/yourusername/skylight-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/skylight-tracker/actions)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🌌 Overview

SkyLight Tracker maps a simple **1–10 light pollution scale** to the Bortle Dark-Sky Scale, giving you:

- **Estimated naked-eye star count** for your location
- **Milky Way visibility** assessment
- **Celestial objects** you can see tonight (naked eye and telescope)
- **Actionable stargazing suggestions** for your conditions
- **Light pollution education** highlighting the importance of dark skies

No external dependencies — pure Python 3.8+.

---

## 📦 Installation

```bash
git clone https://github.com/yourusername/skylight-tracker.git
cd skylight-tracker
pip install -e .
```

---

## 🚀 Quick Start

### Python API

```python
from skylight_tracker import SkyLightTracker

tracker = SkyLightTracker()

# Generate a full report for your location
report = tracker.generate_report(
    light_pollution_level=3,       # 1 (dark) → 10 (city centre)
    location_name="Yorkshire Dales",
)
print(report.summary())
```

**Sample output:**
```
============================================================
  SKYLIGHT TRACKER — STARGAZING REPORT
============================================================
  Location   : Yorkshire Dales
  Pollution  : 3/10
  Bortle     : 3 — Rural sky
  Quality    : Good (77/100)
  Stars Visible : ~2,600 naked eye
  Stars Hidden  : ~1,948  (43% sky lost)
  Milky Way  : Impressive with good structure
  Limit Mag  : 6.6
============================================================
```

### CLI

```bash
# Full report
python -m skylight_tracker report 3 --location "Yorkshire Dales"

# Compare two pollution levels
python -m skylight_tracker compare 2 8

# Quick check
python -m skylight_tracker quick 5

# Show all levels at a glance
python -m skylight_tracker all-levels
```

---

## 🔢 Light Pollution Scale

| Level | Bortle | Quality     | Naked-Eye Stars | Milky Way                       |
|-------|--------|-------------|----------------:|---------------------------------|
| 1     | 1      | Excellent   | ~4,548          | Spectacular — causes shadows    |
| 2     | 2      | Excellent   | ~3,600          | Brilliant with intricate detail |
| 3     | 3      | Good        | ~2,600          | Impressive with good structure  |
| 4     | 4      | Good        | ~1,900          | Still visible with good detail  |
| 5     | 5      | Moderate    | ~1,200          | Washed out, pale overhead       |
| 6     | 6      | Moderate    | ~800            | Only visible near zenith        |
| 7     | 7      | Poor        | ~500            | Invisible or barely visible     |
| 8     | 8      | Poor        | ~300            | Not visible                     |
| 9–10  | 9      | Very Poor   | ~100            | Not visible                     |

---

## 📖 API Reference

### `SkyLightTracker`

```python
tracker = SkyLightTracker(seed=None)
```

| Method | Description |
|--------|-------------|
| `assess_sky_quality(level)` | Returns a `SkyQuality` object for pollution level 1-10 |
| `predict_visible_objects(sky_quality)` | Dict of naked-eye and telescope targets |
| `get_suggestions(level, count=4)` | Actionable tips for your conditions |
| `get_pollution_facts(count=3)` | Light pollution education facts |
| `compare_levels(level_a, level_b)` | Side-by-side quality comparison |
| `generate_report(level, location, ...)` | Full `StargazingReport` |
| `create_session(session_id)` | Multi-location `ObservationSession` |

### `SkyQuality`

| Attribute | Type | Description |
|-----------|------|-------------|
| `light_pollution_level` | int | Input level (1-10) |
| `bortle_class` | int | Bortle class (1-9) |
| `quality_label` | str | Excellent / Good / Moderate / Poor / Very Poor |
| `sky_quality_score` | float | 0-100 score |
| `naked_eye_stars` | int | Estimated visible stars |
| `limiting_magnitude` | float | Faintest magnitude visible |
| `milky_way_visibility` | str | Description of Milky Way appearance |

### `StargazingReport`

| Attribute | Type | Description |
|-----------|------|-------------|
| `sky_quality` | SkyQuality | Full quality metrics |
| `visible_objects` | list | Naked-eye celestial objects |
| `telescope_objects` | list | Telescope-accessible targets |
| `suggestions` | list | Stargazing tips |
| `stars_lost_to_pollution` | int | Stars hidden vs perfect sky |
| `percentage_sky_lost` | float | % of sky quality lost |

---

## 🔭 Observation Sessions

Track multiple sites in one session:

```python
tracker = SkyLightTracker()
session = tracker.create_session("summer_2024")

session.add_report(tracker.generate_report(2, "Dark Sky Reserve"))
session.add_report(tracker.generate_report(6, "Village Edge"))
session.add_report(tracker.generate_report(9, "City Centre"))

print(f"Average pollution: {session.average_pollution():.1f}/10")
print(f"Best site: {session.best_conditions().location_name}")
```

---

## 🧪 Running Tests

```bash
pip install pytest pytest-cov
pytest tests/ -v --cov=skylight_tracker
```

---

## 🌍 Why Dark Skies Matter

- One-third of humanity can no longer see the Milky Way
- 99% of Europeans and North Americans live under light-polluted skies
- Light pollution disrupts animal migration, plant cycles, and human sleep
- The US wastes **$3 billion/year** on light sent needlessly upward

Learn more: [International Dark-Sky Association](https://darksky.org) | [Light Pollution Map](https://www.lightpollutionmap.info)

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

*"The darkest skies reveal the brightest wonders." — Look up.*
