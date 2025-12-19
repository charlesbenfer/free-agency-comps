# Project Directory Structure

## Overview

This document describes the complete directory structure of the Baseball Free Agent Evaluation System.

## Directory Tree

```
contract_similarity_evaluation/
├── comp_finder_cli.py              # 🎯 Main interactive CLI (600 lines)
├── setup_check.py                  # ✓ Installation verification tool
├── requirements.txt                # 📦 Python dependencies
├── README.md                       # 📖 Project overview and quick start
│
├── data/                          # 💾 Data storage
│   ├── cache/                     # Cached API responses (pickle files)
│   ├── processed/                 # Analysis results and CSV exports
│   │   └── visualizations/        # Generated charts and dashboards
│   └── raw/                       # Raw data from sources (if needed)
│
├── src/                           # 🔧 Source code (core system)
│   ├── __init__.py
│   ├── data/                      # Data collection layer
│   │   ├── __init__.py
│   │   └── collector.py           # BaseballDataCollector class (250 lines)
│   ├── similarity/                # Similarity engine
│   │   ├── __init__.py
│   │   └── scorer.py              # PlayerSimilarityScorer class (250 lines)
│   ├── visualization/             # Visualization layer
│   │   ├── __init__.py
│   │   └── comp_viz.py            # CompVisualization class (400 lines)
│   └── modeling/                  # Future: predictive models
│
├── examples/                      # 📝 Example scripts
│   ├── basic_comp_finder.py       # Simple batter example (155 lines)
│   ├── comp_finder_with_viz.py    # Full analysis with charts (165 lines)
│   └── pitcher_comp_finder.py     # Pitcher example (180 lines)
│
├── docs/                          # 📚 Documentation (15,000+ words)
│   ├── CLI_GUIDE.md               # Complete CLI walkthrough (8,000+ words)
│   ├── CLI_DEMO.md                # Real-world examples (5,000+ words)
│   ├── PITCHER_GUIDE.md           # Pitcher-specific guide (4,000+ words)
│   ├── GETTING_STARTED.md         # Python API tutorial
│   ├── ARCHITECTURE.md            # System design documentation
│   └── PROJECT_SUMMARY.md         # Complete feature overview
│
├── notebooks/                     # 📊 Jupyter notebooks for exploration
└── tests/                         # 🧪 Unit tests (to be implemented)
```

## File Descriptions

### Root Level

| File | Lines | Purpose |
|------|-------|---------|
| `comp_finder_cli.py` | 600 | Main interactive CLI - no coding required |
| `setup_check.py` | 120 | Verifies installation and dependencies |
| `requirements.txt` | 11 | Python package dependencies |
| `README.md` | 100 | Project overview and quick start guide |

### Source Code (`src/`)

| File | Lines | Purpose |
|------|-------|---------|
| `data/collector.py` | 250 | Data fetching, caching, batching for both batters and pitchers |
| `similarity/scorer.py` | 250 | Weighted Euclidean distance similarity algorithm |
| `visualization/comp_viz.py` | 400 | Charts, dashboards, and visualizations |

**Total Production Code**: ~1,500 lines

### Examples

| File | Lines | Purpose |
|------|-------|---------|
| `basic_comp_finder.py` | 155 | Simple batter comp finding example |
| `comp_finder_with_viz.py` | 165 | Full analysis with visualizations |
| `pitcher_comp_finder.py` | 180 | Pitcher-specific example |

**Total Example Code**: ~500 lines

### Documentation (`docs/`)

| File | Words | Purpose |
|------|-------|---------|
| `CLI_GUIDE.md` | 8,000+ | Complete CLI walkthrough with examples |
| `CLI_DEMO.md` | 5,000+ | Real-world usage examples and workflows |
| `PITCHER_GUIDE.md` | 4,000+ | Pitcher-specific analysis guide |
| `GETTING_STARTED.md` | 3,000+ | Python API tutorial and customization |
| `ARCHITECTURE.md` | 4,000+ | System design and technical decisions |
| `PROJECT_SUMMARY.md` | 5,000+ | Complete feature overview |

**Total Documentation**: ~30,000 words across 6 comprehensive guides

## Data Directory

### `data/cache/`
Stores pickle files of fetched data for instant subsequent access:
- `batting_YYYY_YYYY_MinPA.pkl` - Cached batting statistics
- `pitching_YYYY_YYYY_MinIP.pkl` - Cached pitching statistics

**Performance**: First fetch 30-60s, cached access <1s (100x speedup)

### `data/processed/`
Stores analysis results:
- `{player}_comps_{year}.csv` - Comp data with similarity scores
- `{player}_top_comp_breakdown_{year}.csv` - Detailed stat-by-stat comparison
- `visualizations/` - Generated charts and dashboards
  - `{player}_similarity_{year}.png` - Bar chart
  - `{player}_radar_{year}.png` - Radar comparison
  - `{player}_dashboard_{year}.html` - Interactive dashboard

## Usage by User Type

### Quick Analysis (No Coding)
```
comp_finder_cli.py          ← Use this
```

### Python Scripting
```
examples/
├── basic_comp_finder.py     ← Start here
├── comp_finder_with_viz.py  ← Add visualizations
└── pitcher_comp_finder.py   ← For pitchers
```

### Custom Development
```
src/
├── data/collector.py        ← Data layer
├── similarity/scorer.py     ← Algorithm
└── visualization/comp_viz.py ← Charts
```

### Learning the System
```
docs/
├── CLI_GUIDE.md            ← Start here (CLI users)
├── GETTING_STARTED.md      ← Start here (programmers)
├── PITCHER_GUIDE.md        ← For pitcher analysis
└── ARCHITECTURE.md         ← For understanding design
```

## Import Paths

```python
# Data collection
from src.data.collector import BaseballDataCollector

# Similarity scoring
from src.similarity.scorer import PlayerSimilarityScorer

# Visualization
from src.visualization.comp_viz import CompVisualization
```

## Key Design Decisions

### Why `docs/` folder?
- Separates documentation from code
- Easier to navigate and maintain
- Professional organization
- Can be published separately

### Why `examples/` folder?
- Clear separation of library code vs usage examples
- Users can easily find working code to copy
- Examples serve as integration tests

### Why `src/` structure?
- Clean import paths
- Modular architecture
- Easy to test components
- Professional Python package layout

### Why separate `data/cache/` and `data/processed/`?
- Cache is ephemeral (can be deleted and regenerated)
- Processed contains valuable analysis results
- Clear separation of concerns

## File Counts

| Category | Count |
|----------|-------|
| Python source files | 10 |
| Example scripts | 3 |
| Documentation files | 7 |
| Total files | 20 |
| Total lines of code | ~2,000 |
| Total words of docs | ~30,000 |

## What's Where

**Need to...**
- Run analysis without coding? → `comp_finder_cli.py`
- See example code? → `examples/`
- Understand the system? → `docs/ARCHITECTURE.md`
- Learn the CLI? → `docs/CLI_GUIDE.md`
- Learn Python API? → `docs/GETTING_STARTED.md`
- Analyze pitchers? → `docs/PITCHER_GUIDE.md`
- Modify core code? → `src/`
- Find results? → `data/processed/`

## Growth Path

Current structure supports future additions:

```
├── src/
│   ├── modeling/              ← Phase 2: Add contract models
│   │   ├── contract_value.py
│   │   ├── aging_curves.py
│   │   └── projections.py
│
├── tests/                     ← Add comprehensive tests
│   ├── test_collector.py
│   ├── test_scorer.py
│   └── test_visualization.py
│
└── notebooks/                 ← Add analysis notebooks
    ├── exploratory_analysis.ipynb
    └── model_validation.ipynb
```

The modular structure makes it easy to add features without disrupting existing functionality.
