# Pitcher Comparison Guide

## Overview

The system fully supports pitcher analysis with pitcher-specific statistics and similarity algorithms. This guide shows how to find comparable pitchers.

## Quick Start - CLI

```bash
python comp_finder_cli.py
```

Then select:
1. **Player type**: `2` (Pitcher)
2. **Player name**: e.g., "Gerrit Cole"
3. **Year**: e.g., `2019`
4. Follow prompts...

## Quick Start - Python Script

```bash
python examples/pitcher_comp_finder.py
```

## Pitcher-Specific Stats Used

### Primary Stats
- **IP** (Innings Pitched) - Workload
- **ERA** (Earned Run Average) - Run prevention
- **FIP** (Fielding Independent Pitching) - True skill level
- **xFIP** (Expected FIP) - Regression-adjusted FIP
- **WHIP** (Walks + Hits per IP) - Baserunner prevention

### Rate Stats
- **K/9** (Strikeouts per 9 IP) - Strikeout rate
- **BB/9** (Walks per 9 IP) - Control
- **HR/9** (Home runs per 9 IP) - Power suppression
- **K%** (Strikeout percentage) - True talent strikeouts
- **BB%** (Walk percentage) - True talent control

### Overall Value
- **WAR** (Wins Above Replacement) - Total value

## Similarity Algorithm for Pitchers

The system weights pitcher stats differently than batters:

### Default Weights (Pitchers)
- **WAR**: 3.0 - Overall value
- **FIP**: 2.5 - True skill level (most important)
- **xFIP**: 2.0 - Predictive component
- **Age**: 2.0 - Critical for projections
- **K%**: 1.5 - Strikeout talent
- **BB%**: 1.5 - Control talent
- **ERA**: 1.0 - Traditional measure
- **WHIP**: 1.0 - Baserunner prevention
- **IP**: 1.0 - Workload/durability

## Example: Gerrit Cole (2019)

### Target Stats
```
Age: 28
IP: 212.1
ERA: 2.50
FIP: 2.64
WAR: 7.5
K/9: 13.82
BB/9: 2.03
```

### Top 5 Comps
```
1. Chris Sale (2017)     - 90.5/100 similarity
2. Corey Kluber (2017)   - 81.7/100 similarity
3. Chris Sale (2018)     - 79.1/100 similarity
4. Clayton Kershaw (2015)- 78.4/100 similarity
5. Chris Sale (2015)     - 78.1/100 similarity
```

## Using the CLI for Pitchers

### Step-by-Step

1. **Launch CLI**
   ```bash
   python comp_finder_cli.py
   ```

2. **Select Player Type**
   ```
   Player type:
     1. Batter (position players)
     2. Pitcher (starters and relievers)
     q. Quit

   ⚾ Choose (1/2/q): 2
   ```

3. **Enter Pitcher Name**
   ```
   Enter pitcher name (or 'quit' to exit)
   Examples: Gerrit Cole, Jacob deGrom, Sandy Alcantara

   👤 Player: Gerrit Cole
   ```

4. **Enter Year**
   ```
   Enter season year for Gerrit Cole
   Examples: 2022, 2023, 2024
   (or 'back' to change player)

   📅 Year: 2019
   ```

5. **Choose Comparison Range**
   ```
   Use recent history (2011 to 2018)? (y/n): y
   ```

6. **Number of Comps**
   ```
   How many comparable players to show?
   Recommended: 5-10

   🔢 Number of comps (default 5): 5
   ```

7. **Minimum IP**
   ```
   Minimum innings pitched for comparison pool
   Options:
     50  - Include relievers and spot starters
     100 - Regular pitchers (recommended)
     150 - Full-time starters only

   ⚾ Min IP (default 100): 150
   ```

## Using Python for Pitchers

### Basic Example

```python
from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer

# Initialize
collector = BaseballDataCollector()
scorer = PlayerSimilarityScorer(position_type='pitcher')

# Get target pitcher
target = collector.get_player_season_stats("Gerrit Cole", 2019, "pitcher")

# Get comp pool
pool = collector.get_pitching_stats(2010, 2018, min_ip=150)

# Filter by age
age_filtered = pool[
    (pool['Age'] >= target['Age'] - 3) &
    (pool['Age'] <= target['Age'] + 3)
]

# Find comps
comps = scorer.get_top_comps(target, age_filtered, n_comps=10)

# Display
print(comps[['Name', 'Season', 'ERA', 'FIP', 'WAR', 'similarity_score']])
```

### Custom Weights for Different Pitcher Types

#### Power Pitcher (K/9 focus)
```python
power_weights = {
    'WAR': 3.0,
    'K/9': 3.0,      # Emphasize strikeouts
    'K%': 3.0,
    'FIP': 2.5,
    'xFIP': 2.0,
    'Age': 2.0,
    'BB/9': 1.0,     # De-emphasize control
    'ERA': 1.0,
}

scorer = PlayerSimilarityScorer(
    position_type='pitcher',
    stat_weights=power_weights
)
```

#### Control Pitcher (BB/9 focus)
```python
control_weights = {
    'WAR': 3.0,
    'BB/9': 3.0,     # Emphasize control
    'BB%': 3.0,
    'FIP': 2.5,
    'WHIP': 2.5,
    'Age': 2.0,
    'K/9': 1.0,      # De-emphasize strikeouts
    'ERA': 1.5,
}

scorer = PlayerSimilarityScorer(
    position_type='pitcher',
    stat_weights=control_weights
)
```

#### Innings Eater (Durability focus)
```python
durability_weights = {
    'WAR': 3.0,
    'IP': 3.0,       # Emphasize workload
    'FIP': 2.0,
    'ERA': 2.0,
    'Age': 2.0,
    'K/9': 1.0,
    'BB/9': 1.0,
}

scorer = PlayerSimilarityScorer(
    position_type='pitcher',
    stat_weights=durability_weights
)
```

## Common Pitcher Use Cases

### 1. Free Agent Starter Evaluation

```python
# Example: Analyzing a top free agent starter
target = collector.get_player_season_stats("Jacob deGrom", 2023, "pitcher")
pool = collector.get_pitching_stats(2015, 2022, min_ip=150)

comps = scorer.get_top_comps(target, age_filtered, n_comps=10)

# Analyze: How did similar pitchers perform in subsequent years?
# What contracts did they sign?
```

### 2. Reliever Analysis

```python
# Lower IP threshold for relievers
target = collector.get_player_season_stats("Josh Hader", 2023, "pitcher")
pool = collector.get_pitching_stats(2015, 2022, min_ip=50)

# Filter to relievers only
relievers = pool[pool['IP'] < 100]

comps = scorer.get_top_comps(target, relievers, n_comps=10)
```

### 3. Bounce-Back Candidates

```python
# Find pitchers who had similar down years
target = collector.get_player_season_stats("Luis Severino", 2023, "pitcher")

# Look for pitchers with similar "down year" stats
# Then research: Did they bounce back?
```

### 4. Aging Analysis

```python
# How do similar pitchers age?
target_age_30 = collector.get_player_season_stats("Max Scherzer", 2015, "pitcher")
comps = scorer.get_top_comps(target_age_30, pool, n_comps=20)

# For each comp, track their age 31-35 seasons
# Calculate average aging curve
```

## Minimum IP Recommendations

### By Pitcher Type
- **Ace Starters**: 180+ IP
- **Regular Starters**: 150+ IP
- **Back-end Starters**: 100+ IP
- **Swingmen**: 75+ IP
- **Closers/Setup**: 50+ IP
- **All pitchers**: 50+ IP (default 100)

### By Analysis Type
- **Free agent starters**: 150+ IP
- **Comp analysis**: 100+ IP
- **Including relievers**: 50+ IP
- **Deep dive**: No minimum (min_ip=1)

## Output Examples

### CLI Output
```
TARGET PLAYER: GERRIT COLE (2019)
Age: 28 | IP: 212.1 | Team: HOU
ERA: 2.50 | FIP: 2.64 | xFIP: 2.48 | WHIP: 0.89
K/9: 13.82 | BB/9: 2.03 | WAR: 7.5

TOP 5 COMPARABLE PITCHERS

1. Chris Sale (2017)
   Similarity Score:     90.5/100
   Age:                  28
   Team:                 BOS
   Ratios:               2.90 ERA, 2.45 FIP, 0.97 WHIP
   Strikeouts:           12.93 K/9, 1.81 BB/9
   Performance:          214.1 IP, 7.6 WAR
```

### CSV Output
```csv
Name,Season,Age,Team,IP,ERA,FIP,xFIP,WHIP,K/9,BB/9,WAR,similarity_score
Chris Sale,2017,28,BOS,214.1,2.90,2.45,2.65,0.97,12.93,1.81,7.6,90.5
Corey Kluber,2017,31,CLE,203.2,2.25,2.50,2.52,0.87,11.71,1.59,7.2,81.7
...
```

## Visualization Support

All visualization tools work for pitchers:

```python
from src.visualization.comp_viz import CompVisualization

viz = CompVisualization()

# Similarity bar chart
viz.plot_similarity_scores(comps, "Gerrit Cole", save_path="cole_comps.png")

# Radar chart (pitcher stats)
viz.plot_radar_comparison(
    target,
    comps.iloc[0],
    ['ERA', 'FIP', 'xFIP', 'WHIP', 'K/9', 'BB/9', 'WAR'],
    "Gerrit Cole",
    "Chris Sale"
)

# Interactive dashboard
dashboard = viz.create_interactive_comp_dashboard(
    target,
    comps,
    "Gerrit Cole",
    n_comps=10
)
dashboard.write_html("cole_dashboard.html")
```

## Tips for Pitcher Analysis

### 1. Consider Pitcher Type
- **Starters vs Relievers**: Use appropriate IP thresholds
- **Power vs Finesse**: Adjust weights accordingly
- **Groundball vs Flyball**: Consider additional metrics

### 2. Context Matters
- **Park factors**: Home ballpark affects ERA
- **League**: AL vs NL (DH consideration)
- **Era**: Offense levels change over time

### 3. Injury History
- Recent injuries may affect comparability
- Consider filtering out injury-shortened seasons
- Look for similar injury recovery patterns

### 4. Role Changes
- Starter → Reliever transitions
- Closer → Setup role changes
- Different usage patterns

## Common Pitcher Comps

### Elite Aces
- Gerrit Cole → Chris Sale, Corey Kluber
- Jacob deGrom → Pedro Martinez, Randy Johnson
- Max Scherzer → Roger Clemens, Greg Maddux

### Power Pitchers
- Sandy Alcantara → Roy Halladay, CC Sabathia
- Walker Buehler → Madison Bumgarner, Jon Lester

### Control Artists
- Dallas Keuchel → Mark Buehrle, Kyle Hendricks
- Zack Greinke → Greg Maddux, Roy Oswalt

### Late Bloomers
- Rich Hill → R.A. Dickey, Jamie Moyer
- Chris Bassitt → Jason Vargas, Doug Fister

## Troubleshooting

### "No pitchers found"
- Check spelling of pitcher name
- Verify pitcher played that season
- Lower min_ip threshold

### "No comps in age range"
- Widen year range for comparison pool
- Expand age filter (±5 years instead of ±3)

### "Stats don't make sense"
- Some stats may not be available for older seasons
- Verify pitcher type (starter vs reliever)
- Check for injury-shortened seasons

## Next Steps

- **Try the CLI**: `python comp_finder_cli.py` → Choose "2" for pitchers
- **Run example**: `python examples/pitcher_comp_finder.py`
- **Custom analysis**: Use Python API for advanced pitcher-specific analysis
- **Contract integration**: Next phase will add pitcher contract data

## Resources

- **FanGraphs Pitcher Stats**: https://www.fangraphs.com/leaders.aspx?pos=all&stats=pit
- **Pitcher Metrics Glossary**: https://library.fangraphs.com/pitching/
- **ERA vs FIP**: Understanding the difference and which to use
- **Pitcher Aging Curves**: Research on how pitchers decline with age
