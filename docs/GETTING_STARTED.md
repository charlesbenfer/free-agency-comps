# Getting Started Guide

## Quick Start (5 minutes)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `pybaseball` - Baseball data API
- `pandas`, `numpy` - Data processing
- `scikit-learn` - Similarity calculations
- `matplotlib`, `seaborn`, `plotly` - Visualizations

### 2. Run the Basic Example

```bash
python examples/basic_comp_finder.py
```

This will:
- Fetch Cody Bellinger's 2023 stats
- Load historical player data (2010-2022)
- Find his top 5 comparable players
- Display similarity scores and detailed comparison
- Save results to `data/processed/`

**Expected output:**
```
======================================================================
Finding comps for Cody Bellinger (2023 season)
======================================================================

1. Fetching Cody Bellinger's 2023 stats...
   Found! Age: 28, WAR: 4.4, wRC+: 139

2. Fetching comparison pool (2010-2022)...
   Loaded 2847 player-seasons
   Filtered to 456 player-seasons within age range (25 to 31)

3. Calculating similarity scores...

======================================================================
TOP 5 COMPARABLE PLAYERS FOR CODY BELLINGER
======================================================================

1. George Springer (2016)
   Similarity Score: 94.2/100
   Age 27 | PA: 626 | Slash: .261/.359/.457
   HR: 29 | SB: 9 | wRC+: 131 | WAR: 4.1

2. Curtis Granderson (2011)
   Similarity Score: 92.8/100
   ...
```

### 3. Run with Visualizations

```bash
python examples/comp_finder_with_viz.py
```

This generates:
- Similarity score bar chart (PNG)
- Radar comparison chart (PNG)
- Multi-stat comparison (PNG)
- Interactive dashboard (HTML)

**Check output:**
```bash
ls data/processed/visualizations/
```

Open the interactive dashboard:
```bash
# On Mac
open data/processed/visualizations/cody_bellinger_interactive_dashboard.html

# On Linux
xdg-open data/processed/visualizations/cody_bellinger_interactive_dashboard.html

# Or just open in browser manually
```

## Understanding the Results

### Similarity Scores

Scores range from 0-100:
- **95-100**: Nearly identical seasons
- **90-95**: Very strong match
- **85-90**: Good comparable
- **80-85**: Reasonable comp
- **<80**: Weak similarity

### What Makes a Good Comp?

The algorithm considers:
1. **Age** (high weight) - Critical for aging projections
2. **Overall value** (WAR, wRC+) - Similar talent level
3. **Skillset** - Power, speed, discipline profile
4. **Playing time** - Similar PA/IP totals
5. **Performance metrics** - Slash line, advanced stats

### Reading the Output

```
1. George Springer (2016)
   Similarity Score: 94.2/100           ← Overall similarity
   Age 27 | PA: 626 | ...               ← Basic stats
   HR: 29 | SB: 9 | wRC+: 131 | WAR: 4.1 ← Key metrics
```

The detailed breakdown shows:
```
Stat       Target    Comp      Diff      % Diff
Age        28.00     27.00     -1.00     3.6%      ← Very close
WAR        4.40      4.10      -0.30     6.8%
wRC+       139.00    131.00    -8.00     5.8%
HR         26.00     29.00     3.00      11.5%
```

Small percentage differences indicate strong similarity.

## Customizing the Analysis

### Different Player

Edit `examples/basic_comp_finder.py`:

```python
def main():
    player_name = "Juan Soto"        # Change this
    target_year = 2023                # And this
    comp_pool_years = (2010, 2022)

    comps = find_player_comps(
        player_name=player_name,
        target_year=target_year,
        comp_pool_years=comp_pool_years,
        n_comps=5
    )
```

### More Comps

```python
comps = find_player_comps(
    player_name="Cody Bellinger",
    target_year=2023,
    comp_pool_years=(2010, 2022),
    n_comps=20,           # Show top 20 instead of 5
    min_pa=500            # Raise PA threshold for full-time players only
)
```

### Different Year Range

```python
# Use only recent comps
comp_pool_years = (2018, 2022)

# Use longer history
comp_pool_years = (2000, 2022)
```

### Filter by Position

Modify the scorer call in the example:

```python
top_comps = scorer.get_top_comps(
    target_player=target_stats,
    comparison_players=age_filtered_pool,
    n_comps=5,
    position_filter='OF',     # Only outfielders
    exclude_player=player_name
)
```

Position codes:
- `'OF'` - Outfielders
- `'1B'` - First base
- `'SS'` - Shortstop
- `'C'` - Catchers
- etc.

### Custom Stat Weights

Create custom weights for different player types:

```python
# Power hitter weights
power_weights = {
    'WAR': 3.0,
    'HR': 3.0,      # Emphasize power
    'ISO': 3.0,
    'SLG': 2.5,
    'wRC+': 2.5,
    'Age': 2.0,
    'SB': 0.5,      # De-emphasize speed
}

scorer = PlayerSimilarityScorer(stat_weights=power_weights)
```

```python
# Contact/speed weights
speed_weights = {
    'WAR': 3.0,
    'SB': 3.0,      # Emphasize speed
    'AVG': 2.5,
    'BABIP': 2.0,
    'K%': 2.0,
    'Age': 2.0,
    'HR': 0.5,      # De-emphasize power
    'ISO': 0.5,
}

scorer = PlayerSimilarityScorer(stat_weights=speed_weights)
```

## Using in Your Own Code

### Basic Usage

```python
from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer

# Initialize
collector = BaseballDataCollector()
scorer = PlayerSimilarityScorer()

# Get player data
target = collector.get_player_season_stats("Mookie Betts", 2023, "batter")
pool = collector.get_batting_stats(2015, 2022, min_pa=500)

# Find comps
comps = scorer.get_top_comps(target, pool, n_comps=10)

# Access results
for _, comp in comps.iterrows():
    print(f"{comp['Name']} ({comp['Season']}): {comp['similarity_score']:.1f}")
```

### With Visualizations

```python
from src.visualization.comp_viz import CompVisualization

viz = CompVisualization()

# Create plots
viz.plot_similarity_scores(comps, "Mookie Betts", save_path="betts_comps.png")
viz.plot_radar_comparison(target, comps.iloc[0],
                         ['AVG', 'OBP', 'SLG', 'HR', 'SB', 'WAR'],
                         "Mookie Betts", "Top Comp")
```

### Multi-Year Analysis

```python
# Get player's last 3 seasons
recent_stats = collector.get_player_multi_year_stats(
    "Aaron Judge",
    [2021, 2022, 2023],
    "batter"
)

# Calculate weighted average (most recent weighted highest)
weighted = collector.calculate_weighted_recent_stats(
    recent_stats,
    stat_cols=['HR', 'AVG', 'OBP', 'SLG', 'WAR'],
    weights=[0.5, 0.3, 0.2]  # 50% latest, 30% year-1, 20% year-2
)

print(weighted)  # {'weighted_HR': 53.4, 'weighted_WAR': 8.8, ...}
```

## Common Use Cases

### 1. Evaluate Current Free Agent

**Question**: What can we expect from this free agent?

```python
# Example: Pete Alonso after 2024 season
target = collector.get_player_season_stats("Pete Alonso", 2024, "batter")
pool = collector.get_batting_stats(2010, 2023, min_pa=500)

# Filter to 1B/DH power hitters
pool = pool[pool['Pos'].str.contains('1B|DH', na=False)]

comps = scorer.get_top_comps(target, pool, n_comps=10)

# Now research: How did these comps perform in subsequent years?
# How much did they get paid?
# How did they age?
```

### 2. Find Historical Precedents

**Question**: Has anyone had a similar career arc?

```python
# Get player's multi-year performance
player_history = collector.get_player_multi_year_stats(
    "Matt Chapman",
    [2021, 2022, 2023],
    "batter"
)

# Find players with similar 3-year trajectories
# (This would require custom logic to match sequences)
```

### 3. Project Aging

**Question**: How do similar players age from this point?

```python
# Find comps for age 28 season
comps_28 = scorer.get_top_comps(target_age_28, pool, n_comps=20)

# Get their age 29, 30, 31 seasons
for _, comp in comps_28.iterrows():
    player_name = comp['Name']
    future_seasons = collector.get_player_multi_year_stats(
        player_name,
        [comp['Season']+1, comp['Season']+2, comp['Season']+3],
        "batter"
    )
    # Analyze decline/improvement patterns
```

### 4. Build a Projection

**Question**: What's a reasonable WAR expectation?

```python
comps = scorer.get_top_comps(target, pool, n_comps=20)

# Simple average
projected_war = comps['WAR'].mean()
print(f"Projected WAR: {projected_war:.1f}")

# Weighted by similarity
weights = comps['similarity_score'] / comps['similarity_score'].sum()
weighted_war = (comps['WAR'] * weights).sum()
print(f"Weighted WAR: {weighted_war:.1f}")

# Confidence interval
print(f"Range: {comps['WAR'].quantile(0.25):.1f} - {comps['WAR'].quantile(0.75):.1f}")
```

## Troubleshooting

### "Player not found"

**Problem**: `get_player_season_stats()` returns None

**Solutions**:
1. Check spelling and use full name: "Cody Bellinger" not "C. Bellinger"
2. Check the year - player may not have qualified (min PA)
3. Try lowering min_pa: `get_batting_stats(2023, 2023, min_pa=1)`
4. Verify player played that year

### "No valid stat columns"

**Problem**: Similarity calculation fails

**Solutions**:
1. Check that stats exist in both target and pool
2. Use default stats instead of custom list
3. Print available columns: `print(target.index)` and `print(pool.columns)`

### Slow data fetching

**Problem**: Initial run takes 30+ seconds

**Solutions**:
- This is normal for first run (fetching from API)
- Subsequent runs use cache and are instant
- Reduce year range to speed up
- Use lower min_pa to get smaller datasets

### Cache issues

**Problem**: Stale data or want fresh fetch

**Solutions**:
```bash
# Clear cache
rm -rf data/cache/*

# Or delete specific file
rm data/cache/batting_2010_2022_400.pkl
```

## Next Steps

### Explore Notebooks

Create a Jupyter notebook for interactive analysis:

```bash
jupyter notebook
```

```python
# In notebook
from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer
from src.visualization.comp_viz import CompVisualization

# Interactive exploration...
```

### Build Custom Analysis

Create your own script in `examples/`:

```python
# examples/my_analysis.py
from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer

# Your custom analysis here...
```

### Extend the System

1. **Add contract data** - Scrape Spotrac or Cot's
2. **Build models** - Predict future performance
3. **Create web app** - Flask/Streamlit dashboard
4. **Add pitchers** - Extend to pitching comps

### Read the Architecture

See `ARCHITECTURE.md` for detailed system design and extension points.

## Support

### Documentation
- `README.md` - Project overview
- `ARCHITECTURE.md` - System design
- This file - Usage guide

### Code Examples
- `examples/basic_comp_finder.py` - Simple comp finding
- `examples/comp_finder_with_viz.py` - Full analysis with charts

### Data Sources
- [pybaseball docs](https://github.com/jldbc/pybaseball)
- [FanGraphs glossary](https://library.fangraphs.com/)
- [Baseball Reference](https://www.baseball-reference.com/)

## Tips & Best Practices

### 1. Start Simple
- Use default weights first
- Analyze one player thoroughly before batch processing
- Validate results against your intuition

### 2. Interpret Results
- Don't just trust the algorithm - watch the comps play/review their stats
- Consider context (park factors, era, league strength)
- Use multiple similarity measures

### 3. Iterate
- Adjust weights based on results
- Try different age ranges
- Filter by position/role for better matches

### 4. Validate
- Compare to expert opinions (e.g., MLB Trade Rumors predictions)
- Check if comps "feel" right
- Use domain knowledge to sanity-check

### 5. Document
- Save your analyses
- Keep notes on weight adjustments
- Track prediction accuracy over time
