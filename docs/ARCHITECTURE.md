# Project Architecture

## System Overview

This baseball free agent evaluation system uses a **comps-based approach** to project player performance by finding and analyzing historical comparable players.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                        │
│  - Command line tools                                           │
│  - Jupyter notebooks                                            │
│  - Interactive dashboards                                       │
└──────────────────┬──────────────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────────────┐
│                   VISUALIZATION LAYER                           │
│  src/visualization/                                             │
│  - Static plots (matplotlib/seaborn)                            │
│  - Interactive dashboards (plotly)                              │
│  - Comp comparison charts                                       │
│  - Aging curves                                                 │
└──────────────────┬──────────────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────────────┐
│                    MODELING LAYER                               │
│  src/modeling/ (to be implemented)                              │
│  - Contract value prediction                                    │
│  - Performance projection models                                │
│  - Aging curve analysis                                         │
│  - Feature importance analysis                                  │
└──────────────────┬──────────────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────────────┐
│                  SIMILARITY ENGINE                              │
│  src/similarity/                                                │
│  - Multi-dimensional similarity scoring                         │
│  - Weighted distance calculations                               │
│  - Position-specific comparisons                                │
│  - Skill-based clustering                                       │
└──────────────────┬──────────────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────────────┐
│                  DATA PROCESSING LAYER                          │
│  src/data/                                                      │
│  - Data collection and caching                                  │
│  - Feature engineering                                          │
│  - Weighted stat calculations                                   │
│  - Data validation and cleaning                                 │
└──────────────────┬──────────────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────────────┐
│                    DATA SOURCES                                 │
│  - pybaseball (FanGraphs, Baseball Reference)                   │
│  - Lahman database                                              │
│  - Contract data (to be integrated)                             │
└─────────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Data Collection (`src/data/collector.py`)

**Purpose**: Fetch and cache baseball statistics from various sources

**Key Classes**:
- `BaseballDataCollector`: Main interface for data retrieval

**Key Methods**:
- `get_batting_stats()`: Fetch batting statistics for year range
- `get_pitching_stats()`: Fetch pitching statistics
- `get_player_season_stats()`: Get specific player's season
- `get_player_multi_year_stats()`: Multi-season player data
- `calculate_weighted_recent_stats()`: Weighted average of recent performance

**Data Sources**:
- **pybaseball**: Primary source (wraps FanGraphs, Baseball Reference APIs)
- **Local cache**: Pickle files for faster repeated access

**Caching Strategy**:
- Cache files stored in `data/cache/`
- Named by data type, year range, and minimum qualification
- Automatic cache checking before API calls

### 2. Similarity Scoring (`src/similarity/scorer.py`)

**Purpose**: Calculate multi-dimensional similarity between players

**Key Classes**:
- `PlayerSimilarityScorer`: Implements weighted similarity algorithm

**Algorithm**:
1. **Standardization**: Z-score normalization of all stats
2. **Weighting**: Apply importance weights to different stat categories
3. **Distance**: Weighted Euclidean distance calculation
4. **Scoring**: Convert distance to 0-100 similarity score

**Stat Categories & Default Weights**:
- **WAR** (3.0): Overall value
- **wRC+** (2.5): Offensive performance
- **Age** (2.0): Critical for projections
- **Plate discipline** (1.5): BB%, K%
- **Power/Speed** (1.5): HR, ISO, SB
- **Other** (0.5-1.5): AVG, OBP, SLG, BABIP

**Key Methods**:
- `calculate_similarity()`: Core similarity calculation
- `get_top_comps()`: Find N most similar players
- `get_similarity_breakdown()`: Detailed stat-by-stat comparison

**Customization**:
- Position-specific stat selections
- Custom weight schemes
- Age range filtering
- Playing time thresholds

### 3. Visualization (`src/visualization/comp_viz.py`)

**Purpose**: Create visual representations of comp analysis

**Key Classes**:
- `CompVisualization`: Handles all visualization types

**Visualization Types**:

1. **Similarity Score Bar Chart**
   - Horizontal bars showing top N comps
   - Color-coded by similarity strength
   - Includes season year labels

2. **Radar Chart Comparison**
   - Multi-dimensional stat comparison
   - Target vs single comp player
   - Normalized 0-1 scale for each stat

3. **Stat Comparison Bars**
   - Grouped bar charts for multiple stats
   - Target highlighted in red
   - Grid layout for many stats

4. **Interactive Dashboard** (Plotly)
   - Similarity scores
   - WAR comparison
   - Age vs WAR scatter
   - wRC+ comparison
   - Fully interactive with hover details

### 4. Modeling Layer (Future)

**To Be Implemented**:

```python
src/modeling/
├── contract_value.py      # $/WAR predictions
├── performance_proj.py    # Future stat projections
├── aging_curves.py        # Position-specific aging
└── feature_importance.py  # Which stats matter most
```

**Planned Features**:
- **Contract Value Model**: Predict $ value based on comp contracts
- **Performance Projection**: Project future WAR based on comp trajectories
- **Aging Curves**: Model performance decline by position
- **Feature Importance**: Identify most predictive similarity factors

## Data Flow

### Typical Usage Flow

```
1. User specifies target player + year
   ↓
2. DataCollector fetches target stats + comp pool
   ↓
3. SimilarityScorer calculates distances
   ↓
4. Return ranked comps with scores
   ↓
5. Visualization creates charts
   ↓
6. (Future) Modeling predicts contract value
```

### Example Code Flow

```python
# 1. Initialize components
collector = BaseballDataCollector()
scorer = PlayerSimilarityScorer()
viz = CompVisualization()

# 2. Get target player
target = collector.get_player_season_stats("Cody Bellinger", 2023)

# 3. Get comp pool
pool = collector.get_batting_stats(2010, 2022, min_pa=400)

# 4. Filter by age
filtered_pool = pool[pool['Age'].between(target['Age']-3, target['Age']+3)]

# 5. Find comps
comps = scorer.get_top_comps(target, filtered_pool, n_comps=10)

# 6. Visualize
viz.plot_similarity_scores(comps, "Cody Bellinger")
viz.create_interactive_dashboard(target, comps, "Cody Bellinger")
```

## Design Decisions

### Why pybaseball?
- **Comprehensive**: Combines FanGraphs, Baseball Reference, Statcast
- **Maintained**: Active development, up-to-date data
- **Free**: No API keys required
- **Python-native**: Clean pandas DataFrames

### Why weighted Euclidean distance?
- **Interpretable**: Easy to explain to non-technical users
- **Flexible**: Can adjust weights by position/role
- **Proven**: Similar to Bill James' original similarity scores
- **Fast**: Scales well to large player pools

### Why separate visualization layer?
- **Modularity**: Can swap plotting libraries
- **Testing**: Easier to test core logic separately
- **Flexibility**: Support multiple output formats (static, interactive, web)

### Why cache data?
- **Speed**: 10-100x faster than repeated API calls
- **Reliability**: Works offline after initial fetch
- **API limits**: Avoid rate limiting
- **Reproducibility**: Consistent data for analysis

## Extension Points

### Adding New Data Sources

```python
class ContractDataCollector:
    def get_free_agent_contracts(self, year):
        # Scrape Spotrac, Cot's, etc.
        pass
```

### Custom Similarity Algorithms

```python
class MLSimilarityScorer(PlayerSimilarityScorer):
    def train_similarity_model(self, training_data):
        # Use learned embeddings instead of manual weights
        pass
```

### New Visualization Types

```python
def plot_aging_curves(self, comps_df, target_age):
    # Show how comps aged after their contracts
    pass
```

## Performance Considerations

### Bottlenecks
1. **Initial data fetch**: 10-30 seconds for large year ranges
2. **Similarity calculations**: O(n) where n = comp pool size

### Optimizations
- **Caching**: Reduce API calls to zero for repeat runs
- **Age filtering**: Reduce comp pool by 60-80%
- **Vectorized operations**: NumPy for all distance calculations
- **Lazy loading**: Only fetch data when needed

### Scalability
- Current: Handles 10,000+ player-seasons in < 1 second
- Can scale to entire MLB history (20,000+ seasons)
- Memory: ~100MB for full dataset

## Testing Strategy

### Unit Tests (to be implemented)
```
tests/
├── test_collector.py      # Data fetching
├── test_scorer.py         # Similarity calculations
├── test_visualization.py  # Chart generation
└── test_integration.py    # End-to-end workflows
```

### Test Data
- Use known player comps (e.g., 2001 Bonds vs historical seasons)
- Validate similarity scores against expert opinions
- Test edge cases (rookies, injury seasons, outliers)

## Future Enhancements

### Phase 2: Contract Integration
- Integrate Spotrac/Cot's contract data
- Track comp player contract outcomes
- Build contract value prediction models

### Phase 3: Advanced Modeling
- Machine learning for similarity weights
- Multi-year trajectory projections
- Position-specific aging curves
- Park factor adjustments

### Phase 4: Web Application
- Flask/FastAPI backend
- React frontend
- Real-time free agent tracker
- Collaborative scouting reports

### Phase 5: Advanced Analytics
- Statcast integration (exit velo, sprint speed)
- Injury risk modeling
- Platoon split analysis
- Defensive positioning data
