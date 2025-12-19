# Interactive CLI Guide

## Overview

The Comp Finder CLI provides an interactive, user-friendly way to find comparable players without writing any code.

## Quick Start

```bash
python comp_finder_cli.py
```

Then follow the prompts!

## Step-by-Step Walkthrough

### 1. Launch the CLI

```bash
python comp_finder_cli.py
```

You'll see:
```
======================================================================
           ⚾ BASEBALL FREE AGENT COMP FINDER ⚾
======================================================================
```

### 2. Enter Player Name

```
Enter player name (or 'quit' to exit)
Examples: Aaron Judge, Cody Bellinger, Juan Soto

👤 Player:
```

**Examples:**
- `Aaron Judge`
- `Cody Bellinger`
- `Juan Soto`
- `Mookie Betts`

**Tips:**
- Use full name (First Last)
- Capitalization doesn't matter
- Type `quit`, `exit`, or `q` to exit

**Common Issues:**
- ❌ `A. Judge` - Use full first name
- ❌ `judge` - Include first name
- ✅ `Aaron Judge` - Correct!

### 3. Enter Season Year

```
Enter season year for Aaron Judge
Examples: 2022, 2023, 2024
(or 'back' to change player)

📅 Year:
```

**Examples:**
- `2022` - Judge's 62 HR season
- `2023` - Most recent full season
- `2024` - Current season

**Tips:**
- Must be between 1900-2025
- Type `back` to change player name
- Use the player's "platform year" (before free agency)

### 4. Choose Comparison Pool Years

```
Comparison pool year range
(Target year: 2022)

Recommended ranges:
  Recent history:  2014 to 2021
  Extended:        2009 to 2021
  Full database:   2000 to 2021

Use recent history (2014 to 2021)? (y/n):
```

**Option A: Use Defaults** (Recommended)
- Type `y` to use recent history (last 8 years)
- Fast and uses relevant comparisons

**Option B: Custom Range**
- Type `n` to specify custom years
- Then enter start year and end year
- Good for specific historical periods

**Examples:**
```
Use recent history (2014 to 2021)? (y/n): n
Start year (e.g., 2009): 2010
End year (e.g., 2021): 2021
```

**Tips:**
- Recent history (8 years) is usually sufficient
- Extended range (13 years) for more comps
- Full database (20+ years) for historical context
- End year must be before target year

### 5. Number of Comps to Show

```
How many comparable players to show?
Recommended: 5-10

🔢 Number of comps (default 5):
```

**Recommendations:**
- `5` - Quick overview (default)
- `10` - Detailed analysis
- `20` - Comprehensive comparison
- `3` - Just the top matches

**Tips:**
- Press Enter to use default (5)
- More comps = more context
- Fewer comps = easier to digest

### 6. Minimum Plate Appearances

```
Minimum plate appearances for comparison pool
Options:
  200 - Include part-time players
  400 - Regular players (recommended)
  500 - Full-time players only

⚾ Min PA (default 400):
```

**Recommendations:**
- `400` - Best balance (default)
- `500` - Full-time players only
- `300` - Include more part-time players
- `200` - Maximum player pool

**Tips:**
- Higher threshold = better quality comps
- Lower threshold = more potential matches
- Press Enter to use default (400)

### 7. View Results

The CLI will then:

1. **Fetch data** (with progress updates)
   ```
   ──────────────────────────────────────────────────────────────────
     FETCHING DATA
   ──────────────────────────────────────────────────────────────────

   1. Fetching Aaron Judge's 2022 stats...
      ✓ Found! Age: 30, WAR: 11.4

   2. Loading comparison pool (2014-2021)...
      ✓ Loaded 987 player-seasons
      ✓ Filtered to 234 players age 27-33

   3. Calculating similarity scores...
      ✓ Found top 5 comps
   ```

2. **Display target player info**
   ```
   ──────────────────────────────────────────────────────────────────
     TARGET PLAYER: AARON JUDGE (2022)
   ──────────────────────────────────────────────────────────────────

   Age: 30 | PA: 696 | Team: NYY
   Slash: .311/.425/.686
   HR: 62 | SB: 16 | wRC+: 211 | WAR: 11.4
   ```

3. **Show top comparable players**
   ```
   ──────────────────────────────────────────────────────────────────
     TOP 5 COMPARABLE PLAYERS
   ──────────────────────────────────────────────────────────────────

   1. Giancarlo Stanton (2017)
      Similarity Score:     89.3/100
      Age:                  27
      Team:                 MIA
      Slash line:           .281/.376/.631
      Power/Speed:          59 HR, 2 SB
      Performance:          165 wRC+, 7.6 WAR

   2. Barry Bonds (2001)
      Similarity Score:     87.8/100
      ...
   ```

4. **Detailed breakdown vs top comp**
   ```
   ──────────────────────────────────────────────────────────────────
     DETAILED BREAKDOWN: Aaron Judge vs Giancarlo Stanton
   ──────────────────────────────────────────────────────────────────

   Stat       Target       Comp         Difference   % Diff
   ────────────────────────────────────────────────────────
   Age        30.00        27.00           -3.00      10.0% !
   PA         696.00       692.00          -4.00       0.6% ✓
   AVG        0.31         0.28            -0.03      10.0% !
   OBP        0.43         0.38            -0.05      11.6% !
   SLG        0.69         0.63            -0.06       8.7% ~
   HR         62.00        59.00           -3.00       4.8% ✓
   SB         16.00        2.00           -14.00      87.5% !
   wRC+       211.00       165.00         -46.00      21.8% !
   WAR        11.40        7.60            -3.80      33.3% !

   Legend: ✓ = Very close (<5%), ~ = Close (<15%), ! = Different (>15%)
   ```

### 8. Save Results

```
──────────────────────────────────────────────────────────────────
  SAVE RESULTS
──────────────────────────────────────────────────────────────────

Save results to CSV? (y/n):
```

**Option A: Save to CSV**
- Type `y` to save comp data
- Creates CSV file in `data/processed/`
- Includes all stats and similarity scores

**Option B: Skip Saving**
- Type `n` to skip
- Results still visible in terminal

### 9. Generate Visualizations (Optional)

If you chose to save:

```
Generate visualizations? (y/n):
```

**Option A: Generate Charts** (Recommended for presentations)
- Type `y` to create:
  - Similarity bar chart (PNG)
  - Radar comparison chart (PNG)
  - Interactive dashboard (HTML)
- Saved to `data/processed/visualizations/`

**Option B: CSV Only** (Faster)
- Type `n` for just the data files
- Skip visualization generation

### 10. Continue or Exit

```
======================================================================

Analyze another player? (y/n):
```

**Continue:**
- Type `y` to analyze another player
- Starts over from step 2

**Exit:**
- Type `n` to quit
- Shows goodbye message

## Complete Example Session

```
======================================================================
           ⚾ BASEBALL FREE AGENT COMP FINDER ⚾
======================================================================

Enter player name (or 'quit' to exit)
Examples: Aaron Judge, Cody Bellinger, Juan Soto

👤 Player: Aaron Judge

Enter season year for Aaron Judge
Examples: 2022, 2023, 2024
(or 'back' to change player)

📅 Year: 2022

Comparison pool year range
(Target year: 2022)

Recommended ranges:
  Recent history:  2014 to 2021
  Extended:        2009 to 2021
  Full database:   2000 to 2021

Use recent history (2014 to 2021)? (y/n): y

How many comparable players to show?
Recommended: 5-10

🔢 Number of comps (default 5): 5

Minimum plate appearances for comparison pool
Options:
  200 - Include part-time players
  400 - Regular players (recommended)
  500 - Full-time players only

⚾ Min PA (default 400): 400

──────────────────────────────────────────────────────────────────
  FETCHING DATA
──────────────────────────────────────────────────────────────────

1. Fetching Aaron Judge's 2022 stats...
   ✓ Found! Age: 30, WAR: 11.4

2. Loading comparison pool (2014-2021)...
Loading cached batting data from data/cache/batting_2014_2021_400.pkl
   ✓ Loaded 987 player-seasons
   ✓ Filtered to 234 players age 27-33

3. Calculating similarity scores...
   ✓ Found top 5 comps

[Results displayed here...]

──────────────────────────────────────────────────────────────────
  SAVE RESULTS
──────────────────────────────────────────────────────────────────

Save results to CSV? (y/n): y
Generate visualizations? (y/n): y

📊 Generating visualizations...
✓ Saved similarity chart
✓ Saved radar chart
✓ Saved interactive dashboard

📁 All visualizations saved to: data/processed/visualizations

✓ Saved comp data to: data/processed/aaron_judge_comps_2022.csv
✓ Saved breakdown to: data/processed/aaron_judge_top_comp_breakdown_2022.csv

======================================================================

Analyze another player? (y/n): n

👋 Thanks for using Comp Finder! Goodbye.
```

## Command Reference

### At Any Prompt

| Input | Action |
|-------|--------|
| `quit`, `exit`, `q` | Exit the program |
| `back`, `b` | Go back to previous step (where available) |
| Empty (Enter) | Use default value (where available) |

### Navigation

- **Player Name**: Type `quit` to exit
- **Year**: Type `back` to change player
- All other prompts: Must complete or restart

## Tips & Best Practices

### 1. Start with Recent History

For most analyses:
- Use last 8 years of data (default)
- Faster data fetching
- More relevant modern comps

### 2. Use Appropriate PA Thresholds

Match threshold to player type:
- **Star/regular**: 500+ PA
- **Most players**: 400 PA (default)
- **Part-time/platoon**: 300 PA
- **Injury comeback**: 200 PA

### 3. Number of Comps

For different purposes:
- **Quick check**: 3-5 comps
- **Analysis**: 10 comps
- **Research**: 20+ comps

### 4. Save Everything Important

- Always save CSV for future reference
- Generate visualizations for:
  - Presentations
  - Reports
  - Sharing with others

### 5. Use the Interactive Dashboard

The HTML dashboard is great for:
- Exploring comps interactively
- Hovering for details
- Sharing with non-technical users

## Output Files

### CSV Files

**Player comps** (`{player}_comps_{year}.csv`):
- All comp players and their stats
- Similarity scores
- Full stat lines

**Top comp breakdown** (`{player}_top_comp_breakdown_{year}.csv`):
- Stat-by-stat comparison
- Percentage differences
- Weights used

### Visualization Files

**Similarity chart** (`{player}_similarity_{year}.png`):
- Bar chart of top 10 comps
- Color-coded by similarity
- Ready for presentations

**Radar chart** (`{player}_radar_{year}.png`):
- Multi-dimensional comparison
- Target vs best comp
- Shows strengths/weaknesses

**Interactive dashboard** (`{player}_dashboard_{year}.html`):
- 4-panel interactive view
- Similarity, WAR, age, wRC+ comparisons
- Hover for details
- Open in any web browser

## Common Use Cases

### 1. Free Agent Evaluation

```
Player: Juan Soto
Year: 2024
Range: Use recent history (y)
Comps: 10
Min PA: 500
Save: y
Viz: y
```

### 2. Bounce-Back Analysis

```
Player: Cody Bellinger
Year: 2023
Range: Extended (n) → 2010-2022
Comps: 15
Min PA: 400
Save: y
Viz: y
```

### 3. Historical Comparison

```
Player: Barry Bonds
Year: 2001
Range: Full database (n) → 1990-2000
Comps: 20
Min PA: 500
Save: y
Viz: y
```

### 4. Quick Check

```
Player: Mookie Betts
Year: 2023
Range: Use recent history (y)
Comps: 5
Min PA: 400
Save: n
Viz: n
```

## Keyboard Shortcuts

While the CLI doesn't have built-in shortcuts, you can use terminal features:

- **Ctrl+C**: Force quit (emergency exit)
- **Up arrow**: Recall previous input (terminal history)
- **Tab**: Auto-complete file paths (terminal feature)

## Troubleshooting

### "Player not found"

**Causes:**
- Spelling error
- Player didn't play that year
- Player didn't meet PA threshold

**Solutions:**
1. Check spelling on Baseball Reference
2. Verify player played that season
3. Try different year

### "No players found in age range"

**Causes:**
- Comp pool too small
- Unusual age or stats

**Solutions:**
1. Widen year range (use extended or full database)
2. Lower min PA threshold
3. Try different target year

### "HTTP 500 Error"

**Causes:**
- FanGraphs server issue
- Internet connection problem

**Solutions:**
1. Wait a minute and try again
2. Use smaller year range
3. Check internet connection

### Slow Performance

**Causes:**
- Large year range
- First time fetching data

**Solutions:**
1. Wait for initial fetch (caches for future)
2. Use recent history instead of full database
3. Cached runs are instant

See `TROUBLESHOOTING.md` for more help.

## Advanced Usage

### Analyzing Multiple Players

Create a list and run through them:

```bash
# players.txt
Aaron Judge,2022
Juan Soto,2024
Cody Bellinger,2023
```

Then analyze each one interactively.

### Batch Processing

For automated analysis, use the Python examples:
- `examples/basic_comp_finder.py`
- `examples/comp_finder_with_viz.py`

### Custom Analysis

For specialized needs:
1. Use the CLI to get initial results
2. Load the CSV in Python/R/Excel
3. Perform custom analysis
4. Refer to `GETTING_STARTED.md` for code examples

## Comparison with Other Tools

### CLI vs Example Scripts

**CLI Advantages:**
- ✅ No coding required
- ✅ Interactive and user-friendly
- ✅ Input validation
- ✅ Helpful prompts and guidance

**Example Script Advantages:**
- ✅ Automatable/repeatable
- ✅ Can batch process
- ✅ More customization options
- ✅ Better for programming workflows

**When to use each:**
- **CLI**: Quick analyses, exploratory work, demos
- **Scripts**: Automation, batch processing, custom workflows

### CLI vs Jupyter Notebooks

**CLI Advantages:**
- ✅ Faster for single queries
- ✅ No notebook setup required
- ✅ Terminal-only (no browser)

**Notebook Advantages:**
- ✅ Visual exploration
- ✅ Iterative analysis
- ✅ Documentation alongside code
- ✅ Better for research

## FAQ

**Q: Can I analyze pitchers?**
A: Not yet - currently batter-only. Pitcher support coming in future update.

**Q: Can I filter by position?**
A: Not in CLI yet. Use Python scripts for position filtering (see `GETTING_STARTED.md`).

**Q: How do I view old results?**
A: Check `data/processed/` folder for CSV files. HTML dashboards are in `data/processed/visualizations/`.

**Q: Can I customize similarity weights?**
A: Not in CLI yet. Use Python scripts for custom weights (see `GETTING_STARTED.md`).

**Q: Is my analysis saved automatically?**
A: No - you must say "yes" when prompted to save results.

**Q: Can I export to Excel?**
A: CSV files open directly in Excel. HTML dashboards open in any browser.

**Q: What if I make a typo?**
A: Type `back` at the year prompt, or `quit` and restart.

**Q: Can I run this on a server?**
A: Yes! Works great over SSH. Visualizations still generate (but you'll need to download them to view).

## Next Steps

- **First time?** Run `python comp_finder_cli.py` and try Aaron Judge 2022
- **Want automation?** See `examples/basic_comp_finder.py`
- **Need customization?** Read `GETTING_STARTED.md`
- **Want more features?** Check `ARCHITECTURE.md` for extension points
