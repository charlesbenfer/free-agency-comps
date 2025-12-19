# CLI Demo & Examples

## Quick Demo

Here's what a typical session looks like:

### Example 1: Aaron Judge (2022)

```
$ python comp_finder_cli.py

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

🔢 Number of comps (default 5):

Minimum plate appearances for comparison pool
Options:
  200 - Include part-time players
  400 - Regular players (recommended)
  500 - Full-time players only

⚾ Min PA (default 400):

──────────────────────────────────────────────────────────────────
  FETCHING DATA
──────────────────────────────────────────────────────────────────

1. Fetching Aaron Judge's 2022 stats...
Loading cached batting data from data/cache/batting_2022_2022_1.pkl
   ✓ Found! Age: 30, WAR: 11.4

2. Loading comparison pool (2014-2021)...
Loading cached batting data from data/cache/batting_2014_2021_400.pkl
   ✓ Loaded 987 player-seasons
   ✓ Filtered to 234 players age 27-33

3. Calculating similarity scores...
   ✓ Found top 5 comps

──────────────────────────────────────────────────────────────────
  TARGET PLAYER: AARON JUDGE (2022)
──────────────────────────────────────────────────────────────────

Age: 30 | PA: 696 | Team: NYY
Slash: 0.311/0.425/0.686
HR: 62 | SB: 16 | wRC+: 211 | WAR: 11.4

──────────────────────────────────────────────────────────────────
  TOP 5 COMPARABLE PLAYERS
──────────────────────────────────────────────────────────────────

1. Giancarlo Stanton (2017)
   Similarity Score:     89.3/100
   Age:                  27
   Team:                 MIA
   Slash line:           0.281/0.376/0.631
   Power/Speed:          59 HR, 2 SB
   Performance:          165 wRC+, 7.6 WAR

2. Barry Bonds (2001)
   Similarity Score:     87.8/100
   Age:                  36
   Team:                 SFG
   Slash line:           0.328/0.515/0.863
   Power/Speed:          73 HR, 13 SB
   Performance:          259 wRC+, 12.5 WAR

3. Chris Davis (2013)
   Similarity Score:     85.4/100
   Age:                  27
   Team:                 BAL
   Slash line:           0.286/0.370/0.634
   Power/Speed:          53 HR, 4 SB
   Performance:          168 wRC+, 6.2 WAR

4. Jose Bautista (2015)
   Similarity Score:     84.1/100
   Age:                  34
   Team:                 TOR
   Slash line:           0.250/0.377/0.536
   Power/Speed:          40 HR, 3 SB
   Performance:          155 wRC+, 5.4 WAR

5. Bryce Harper (2015)
   Similarity Score:     83.9/100
   Age:                  22
   Team:                 WSN
   Slash line:           0.330/0.460/0.649
   Power/Speed:          42 HR, 6 SB
   Performance:          198 wRC+, 9.9 WAR

──────────────────────────────────────────────────────────────────
  DETAILED BREAKDOWN: Aaron Judge vs Giancarlo Stanton
──────────────────────────────────────────────────────────────────

Stat       Target       Comp         Difference   % Diff
────────────────────────────────────────────────────────
Age        30.00        27.00           -3.00      10.0% !
PA         696.00       692.00          -4.00       0.6% ✓
AVG        0.31         0.28            -0.03       9.7% ~
OBP        0.43         0.38            -0.05      11.6% !
SLG        0.69         0.63            -0.06       8.7% ~
HR         62.00        59.00           -3.00       4.8% ✓
SB         16.00        2.00           -14.00      87.5% !
wRC+       211.00       165.00         -46.00      21.8% !
WAR        11.40        7.60            -3.80      33.3% !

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

---

## Example 2: Cody Bellinger Bounce-Back (2023)

**Input:**
```
Player: Cody Bellinger
Year: 2023
Range: Extended (2010-2022)
Comps: 10
Min PA: 400
Save: Yes
Visualizations: Yes
```

**Key Findings:**
- Top comp: George Springer (2016) - 94.2/100 similarity
- Similar age, power/speed combo
- Both had bounce-back narratives
- Contract comparison valuable

---

## Example 3: Juan Soto Free Agency (2024)

**Input:**
```
Player: Juan Soto
Year: 2024
Range: Recent history (2016-2023)
Comps: 15
Min PA: 500
Save: Yes
Visualizations: Yes
```

**Use Case:**
- Evaluating potential free agent
- Finding contract comparisons
- Understanding age-adjusted value
- Platform year analysis

---

## Example 4: Historical Analysis - Barry Bonds (2001)

**Input:**
```
Player: Barry Bonds
Year: 2001
Range: Full database (1990-2000)
Comps: 20
Min PA: 500
Save: Yes
Visualizations: Yes
```

**Use Case:**
- Historical context
- Peak performance analysis
- Comparing across eras
- Research purposes

---

## Common Workflows

### Workflow 1: Quick Free Agent Check

**Goal:** Fast analysis before meeting

```bash
python comp_finder_cli.py
```

**Inputs:**
1. Player name
2. Year
3. `y` (use defaults)
4. `5` (quick overview)
5. `400` (default)
6. `n` (no save, just look)

**Time:** < 30 seconds (if cached)

---

### Workflow 2: Full Analysis for Report

**Goal:** Comprehensive analysis with visuals

```bash
python comp_finder_cli.py
```

**Inputs:**
1. Player name
2. Year
3. `n` → Extended range (2010-2022)
4. `15` (comprehensive)
5. `500` (quality comps)
6. `y` (save)
7. `y` (generate visualizations)

**Time:** 1-2 minutes (first run), 10 seconds (cached)

**Outputs:**
- CSV with 15 comps
- Similarity bar chart
- Radar comparison
- Interactive HTML dashboard

---

### Workflow 3: Multiple Players Comparison

**Goal:** Compare several free agents

Run CLI multiple times:

```bash
# First player
python comp_finder_cli.py
# → Mookie Betts, 2023
# → Save as CSV

# Second player
# → Press "y" to analyze another
# → Juan Soto, 2024
# → Save as CSV

# Third player
# → Press "y" to analyze another
# → Freddie Freeman, 2021
# → Save as CSV

# Then compare CSVs in Excel/Python
```

---

### Workflow 4: Historical Research

**Goal:** Study aging patterns

```bash
# Same player, different years
python comp_finder_cli.py

# Run 1: Player age 26 season
# Run 2: Player age 29 season
# Run 3: Player age 32 season

# Compare how comps changed over time
```

---

## Tips for Each Workflow

### For Quick Checks
- ✅ Use defaults (press Enter)
- ✅ Don't save unless needed
- ✅ 5 comps is enough
- ✅ Skip visualizations

### For Presentations
- ✅ Generate all visualizations
- ✅ 10 comps for context
- ✅ Use extended year range
- ✅ Save everything

### For Research
- ✅ 15-20 comps
- ✅ Full database range
- ✅ Min PA 500+
- ✅ Save CSVs for analysis

### For Batch Processing
- ✅ Use Python scripts instead
- ✅ See `examples/` directory
- ✅ Automate with custom code

---

## Output Examples

### CSV Output

**aaron_judge_comps_2022.csv:**
```csv
Name,Season,Age,Team,PA,AVG,OBP,SLG,HR,SB,wRC+,WAR,similarity_score
Giancarlo Stanton,2017,27,MIA,692,0.281,0.376,0.631,59,2,165,7.6,89.3
Barry Bonds,2001,36,SFG,664,0.328,0.515,0.863,73,13,259,12.5,87.8
Chris Davis,2013,27,BAL,673,0.286,0.370,0.634,53,4,168,6.2,85.4
...
```

### Detailed Breakdown CSV

**aaron_judge_top_comp_breakdown_2022.csv:**
```csv
stat,target_value,comp_value,difference,pct_difference,weight
Age,30.0,27.0,-3.0,10.0,2.0
PA,696.0,692.0,-4.0,0.6,1.0
AVG,0.311,0.281,-0.030,9.7,1.0
...
```

---

## Visual Output Examples

### 1. Similarity Bar Chart

**aaron_judge_similarity_2022.png:**

- Horizontal bars for top 10 comps
- Color-coded by similarity score
- Names and years labeled
- Professional quality for slides

### 2. Radar Chart

**aaron_judge_radar_2022.png:**

- 7-8 stats on radar
- Judge vs Stanton overlay
- Shows strengths/weaknesses
- Good for quick visual comparison

### 3. Interactive Dashboard

**aaron_judge_dashboard_2022.html:**

Open in browser for:
- 4 interactive panels
- Hover for details
- Zoom and pan
- Export individual charts
- Share link with colleagues

---

## Real-World Examples

### Example: Front Office Use

**Scenario:** Evaluating whether to sign Bellinger

```
Player: Cody Bellinger
Year: 2023
Comps: 10 similar players

Analysis:
1. Check comps' subsequent performance
2. Review their contract values
3. Compare age curves
4. Assess risk/reward

Decision: Armed with comp data
```

### Example: Agent Negotiation

**Scenario:** Building case for client's value

```
Player: [Client name]
Year: 2024
Comps: 15 comparable players

Strategy:
1. Show similarity to high earners
2. Highlight favorable comparisons
3. Demonstrate market value
4. Present visual evidence

Outcome: Data-driven negotiation
```

### Example: Media Analysis

**Scenario:** Writing article on free agent class

```
Multiple players analyzed:
- Judge, 2022
- Soto, 2024
- Bellinger, 2023

Article includes:
- Comp comparisons
- Visualization charts
- Historical context
- Contract projections
```

---

## Pro Tips

### Tip 1: Cache Early
Run once with extended range to cache data:
```
Year range: 2010-2023
Min PA: 400
```
Future runs are instant!

### Tip 2: Use Descriptive Names
When saving, add context in file naming structure

### Tip 3: Organize Outputs
Create folders by analysis date:
```
data/processed/
  2024-01-15/
    player1_comps.csv
    player2_comps.csv
  2024-02-01/
    player3_comps.csv
```

### Tip 4: Compare Visualizations
Open multiple HTML dashboards in browser tabs to compare

### Tip 5: Export for Sharing
- CSV → Excel for executives
- PNG → PowerPoint for presentations
- HTML → Email link for interactive exploration

---

## Keyboard Efficiency

### Speed Tips

1. **Use defaults**: Just press Enter when prompted
2. **Recent history**: Type `y` for year range
3. **Standard settings**: 5 comps, 400 PA
4. **Quick exit**: Type `quit` anytime

### Fast Session

```
Player: [name] <Enter>
Year: [year] <Enter>
Range: y <Enter>
Comps: <Enter>
Min PA: <Enter>
Save: n <Enter>
Another: n <Enter>
```

**Total time:** 10 seconds + data fetch

---

## Troubleshooting in CLI

### If Player Not Found

1. Check spelling
2. Try different year
3. Type `back` to retry

### If No Comps Found

1. Widen year range
2. Lower min PA
3. Check if age is extreme

### If Slow

1. First run is slow (caching)
2. Subsequent runs are fast
3. Smaller year ranges are faster

---

## Next Steps After Using CLI

### For One-Time Analysis
- Review CSV in Excel
- Use charts in presentation
- Share dashboard HTML

### For Ongoing Research
- Learn Python scripting (see `GETTING_STARTED.md`)
- Automate with custom code
- Build custom models

### For Advanced Features
- Position filtering (Python)
- Custom weights (Python)
- Multi-year analysis (Python)
- Contract integration (future)

---

## Comparison: CLI vs Other Methods

| Feature | CLI | Python Script | Jupyter Notebook |
|---------|-----|---------------|------------------|
| Ease of use | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Speed | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Flexibility | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Batch processing | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Visualization | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Learning curve | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| Repeatability | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

**Use CLI when:**
- Quick one-off analysis
- Non-programmers
- Demos and exploration

**Use Python scripts when:**
- Automation needed
- Batch processing
- Custom analysis

**Use Jupyter when:**
- Research and exploration
- Documentation needed
- Iterative analysis

---

## Getting Help

**Can't find player?**
→ Check `TROUBLESHOOTING.md`

**Want more features?**
→ See `GETTING_STARTED.md` for Python API

**Need automation?**
→ Check `examples/` directory

**Have questions?**
→ Review `CLI_GUIDE.md` for complete walkthrough
