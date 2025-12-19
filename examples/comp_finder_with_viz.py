"""
Enhanced example: Find comps and create visualizations.

This demonstrates the full pipeline:
1. Find comparable players
2. Generate similarity score visualizations
3. Create detailed stat comparisons
4. Build interactive dashboard
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer
from src.visualization.comp_viz import CompVisualization
import pandas as pd


def analyze_free_agent_with_viz(player_name: str, target_year: int,
                                comp_pool_years: tuple, n_comps: int = 10):
    """
    Complete analysis with visualizations for a free agent.

    Args:
        player_name: Name of target player
        target_year: Year to use for target stats
        comp_pool_years: Tuple of (start_year, end_year) for comp pool
        n_comps: Number of comps to find
    """
    print(f"\n{'='*70}")
    print(f"COMPREHENSIVE FREE AGENT ANALYSIS: {player_name}")
    print(f"{'='*70}\n")

    # Initialize components
    collector = BaseballDataCollector()
    scorer = PlayerSimilarityScorer(position_type='batter')
    viz = CompVisualization()

    # 1. Get target player stats
    print(f"1. Fetching {player_name}'s {target_year} stats...")
    target_stats = collector.get_player_season_stats(player_name, target_year, 'batter')

    if target_stats is None:
        print(f"Error: Could not find player stats")
        return

    target_age = target_stats.get('Age', 30)
    print(f"   ✓ Found! Age: {target_age}, WAR: {target_stats.get('WAR', 0):.1f}")

    # 2. Build comp pool
    print(f"\n2. Building comparison pool ({comp_pool_years[0]}-{comp_pool_years[1]})...")
    comp_pool = collector.get_batting_stats(
        comp_pool_years[0],
        comp_pool_years[1],
        min_pa=400
    )

    # Filter by age
    age_filtered = comp_pool[
        (comp_pool['Age'] >= target_age - 3) &
        (comp_pool['Age'] <= target_age + 3)
    ].copy()

    print(f"   ✓ {len(age_filtered)} player-seasons in age range {target_age-3} to {target_age+3}")

    # 3. Find comps
    print(f"\n3. Calculating similarity scores for {len(age_filtered)} players...")
    comps = scorer.get_top_comps(
        target_player=target_stats,
        comparison_players=age_filtered,
        n_comps=n_comps,
        exclude_player=player_name
    )

    print(f"   ✓ Top {n_comps} comps identified")

    # 4. Display results
    print(f"\n{'='*70}")
    print(f"TOP {n_comps} COMPARABLE PLAYERS")
    print(f"{'='*70}\n")

    for idx, (_, player) in enumerate(comps.head(n_comps).iterrows(), 1):
        print(f"{idx}. {player['Name']} ({int(player['Season'])}) - "
              f"Similarity: {player['similarity_score']:.1f}/100")
        print(f"   Age {player['Age']:.0f} | "
              f"{player.get('AVG', 0):.3f}/{player.get('OBP', 0):.3f}/{player.get('SLG', 0):.3f} | "
              f"{player.get('HR', 0):.0f} HR | "
              f"{player.get('WAR', 0):.1f} WAR")

    # 5. Create visualizations
    print(f"\n4. Generating visualizations...")

    output_dir = Path(__file__).parent.parent / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    viz_dir = output_dir / "visualizations"
    viz_dir.mkdir(exist_ok=True)

    player_slug = player_name.replace(' ', '_').lower()

    # Similarity score chart
    print(f"   - Similarity scores bar chart...")
    fig1 = viz.plot_similarity_scores(
        comps,
        player_name,
        n_comps=n_comps,
        save_path=viz_dir / f"{player_slug}_similarity_scores.png"
    )

    # Radar chart for top comp
    if len(comps) > 0:
        print(f"   - Radar chart vs top comp...")
        top_comp = comps.iloc[0]
        stat_cols = ['AVG', 'OBP', 'SLG', 'HR', 'SB', 'wRC+', 'WAR']

        fig2 = viz.plot_radar_comparison(
            target_stats,
            top_comp,
            stat_cols,
            player_name,
            f"{top_comp['Name']} ({int(top_comp['Season'])})",
            save_path=viz_dir / f"{player_slug}_radar_comparison.png"
        )

    # Stat comparison bars
    print(f"   - Multi-stat comparison charts...")
    stat_cols = ['WAR', 'wRC+', 'HR', 'SB', 'AVG', 'OBP', 'SLG', 'BB%', 'K%']
    stat_cols = [s for s in stat_cols if s in comps.columns]

    fig3 = viz.plot_stat_comparison_bars(
        target_stats,
        comps,
        stat_cols[:6],  # Limit to 6 stats for clean display
        player_name,
        n_comps=5,
        save_path=viz_dir / f"{player_slug}_stat_comparisons.png"
    )

    # Interactive dashboard
    print(f"   - Interactive dashboard...")
    fig4 = viz.create_interactive_comp_dashboard(
        target_stats,
        comps,
        player_name,
        n_comps=n_comps
    )
    fig4.write_html(viz_dir / f"{player_slug}_interactive_dashboard.html")

    print(f"\n   ✓ All visualizations saved to: {viz_dir}")

    # 6. Save detailed comp data
    print(f"\n5. Saving detailed results...")

    # Save comp data
    save_cols = ['Name', 'Season', 'Age', 'Team', 'PA', 'AVG', 'OBP', 'SLG',
                'HR', 'SB', 'BB%', 'K%', 'wOBA', 'wRC+', 'WAR',
                'similarity_score', 'distance']
    save_cols = [c for c in save_cols if c in comps.columns]

    output_file = output_dir / f"{player_slug}_comps_{target_year}.csv"
    comps[save_cols].to_csv(output_file, index=False)

    print(f"   ✓ Comp data saved to: {output_file}")

    # Save detailed breakdown for top comp
    if len(comps) > 0:
        breakdown = scorer.get_similarity_breakdown(
            target_stats,
            comps.iloc[0],
            stat_cols=['Age', 'PA', 'AVG', 'OBP', 'SLG', 'HR', 'SB',
                      'BB%', 'K%', 'wRC+', 'WAR']
        )
        breakdown_file = output_dir / f"{player_slug}_top_comp_breakdown.csv"
        breakdown.to_csv(breakdown_file, index=False)

        print(f"   ✓ Detailed breakdown saved to: {breakdown_file}")

    print(f"\n{'='*70}")
    print(f"ANALYSIS COMPLETE!")
    print(f"{'='*70}\n")

    print(f"Summary:")
    print(f"  - Found {len(comps)} comparable players")
    print(f"  - Top match: {comps.iloc[0]['Name']} ({int(comps.iloc[0]['Season'])}) "
          f"with {comps.iloc[0]['similarity_score']:.1f}/100 similarity")
    print(f"  - Visualizations: {viz_dir}")
    print(f"  - Data files: {output_dir}")
    print()


def main():
    """
    Run analysis for Cody Bellinger as example.
    """

    # Example: Cody Bellinger's 2023 bounce-back season
    analyze_free_agent_with_viz(
        player_name="Cody Bellinger",
        target_year=2023,
        comp_pool_years=(2010, 2022),
        n_comps=10
    )


if __name__ == "__main__":
    main()
