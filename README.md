# Baseball Free Agent Evaluation System

A comps-based projection system for evaluating free agents by analyzing historical comparable players.

## Project Overview

This system finds historical comparable players based on similarity metrics and tracks their post-signing performance to build predictive models for current free agents.

## Features

- **Full Support for Batters AND Pitchers**: Analyze both position players and pitchers with appropriate stats
- **Player Similarity Engine**: Multi-dimensional similarity scoring based on age, stats, position, and skillset
- **Performance Tracking**: Analysis of comp player performance in years following free agent signing
- **Predictive Modeling**: Statistical models for projecting future value based on historical comps
- **Visualizations**: Interactive dashboards showing similarity scores, aging curves, and expected value ranges
- **Interactive CLI**: No coding required - user-friendly command-line interface

## Installation

```bash
pip install -r requirements.txt
```

## Project Structure

```
contract_similarity_evaluation/
├── comp_finder_cli.py         # Interactive CLI (main entry point)
├── setup_check.py             # Installation verification
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── data/                      # Data storage
│   ├── raw/                   # Raw data from sources
│   ├── processed/             # Cleaned and processed data
│   └── cache/                 # Cached API responses
├── src/                       # Source code
│   ├── data/                  # Data collection and processing
│   │   └── collector.py       # BaseballDataCollector class
│   ├── similarity/            # Similarity algorithms
│   │   └── scorer.py          # PlayerSimilarityScorer class
│   ├── modeling/              # Predictive models (future)
│   └── visualization/         # Plotting and dashboards
│       └── comp_viz.py        # CompVisualization class
├── examples/                  # Example scripts and use cases
│   ├── basic_comp_finder.py        # Simple batter example
│   ├── comp_finder_with_viz.py     # Full analysis with charts
│   └── pitcher_comp_finder.py      # Pitcher example
├── docs/                      # Documentation
│   ├── CLI_GUIDE.md           # Complete CLI walkthrough
│   ├── CLI_DEMO.md            # Real-world examples
│   ├── PITCHER_GUIDE.md       # Pitcher-specific guide
│   ├── GETTING_STARTED.md     # Python API tutorial
│   ├── ARCHITECTURE.md        # System design documentation
│   └── PROJECT_SUMMARY.md     # Complete feature overview
├── notebooks/                 # Jupyter notebooks for exploration
└── tests/                     # Unit tests (to be implemented)
```

## Quick Start

### Interactive CLI (Easiest!)

```bash
# Install dependencies
pip install -r requirements.txt

# Launch interactive CLI
python comp_finder_cli.py

# Follow the prompts to find comps!
```

### Example Scripts

```bash
# Run basic example
python examples/basic_comp_finder.py

# Run with visualizations
python examples/comp_finder_with_viz.py
```

### Documentation

- **CLI Guide**: [`docs/CLI_GUIDE.md`](docs/CLI_GUIDE.md) - Complete interactive CLI walkthrough
- **Pitcher Guide**: [`docs/PITCHER_GUIDE.md`](docs/PITCHER_GUIDE.md) - Pitcher-specific analysis guide
- **Getting Started**: [`docs/GETTING_STARTED.md`](docs/GETTING_STARTED.md) - Detailed usage guide for coding
- **Architecture**: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) - System design documentation
- **Project Summary**: [`docs/PROJECT_SUMMARY.md`](docs/PROJECT_SUMMARY.md) - Complete feature overview

## Data Sources

- **pybaseball**: Primary Python interface to baseball data
- **FanGraphs**: Advanced metrics and contract data
- **Baseball Reference**: Historical statistics
- **Lahman Database**: Comprehensive historical data
