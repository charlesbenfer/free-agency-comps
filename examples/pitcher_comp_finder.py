"""
Example: Find comparable pitchers.

This demonstrates pitcher similarity analysis using Gerrit Cole as an example.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer
import pandas as pd


def find_pitcher_comps(player_name: str, target_year: int, comp_pool_years: tuple,
                       n_comps: int = 5, min_ip: int = 100):
    """
    Find comparable pitchers for a given free agent.

    Args:
        player_name: Name of target pitcher (e.g., "Gerrit Cole")
        target_year: Year to use for target pitcher's stats
        comp_pool_years: Tuple of (start_year, end_year) for comp pool
        n_comps: Number of comps to return
        min_ip: Minimum innings pitched for comparison pool

    Returns:
        DataFrame with top comparable pitchers
    """
    print(f"\n{'='*70}")
    print(f"Finding comps for {player_name} ({target_year} season)")
    print(f"{'='*70}\n")

    # Initialize data collector
    collector = BaseballDataCollector()

    # Get target pitcher's stats for the specified year
    print(f"1. Fetching {player_name}'s {target_year} stats...")
    target_stats = collector.get_player_season_stats(player_name, target_year, 'pitcher')

    if target_stats is None:
        print(f"Error: Could not find {player_name}'s stats for {target_year}")
        return None

    print(f"   Found! Age: {target_stats.get('Age', 'N/A')}, "
          f"IP: {target_stats.get('IP', 'N/A'):.1f}, "
          f"ERA: {target_stats.get('ERA', 'N/A'):.2f}, "
          f"FIP: {target_stats.get('FIP', 'N/A'):.2f}, "
          f"WAR: {target_stats.get('WAR', 'N/A'):.1f}")

    # Get pool of potential comparable pitchers
    print(f"\n2. Fetching comparison pool ({comp_pool_years[0]}-{comp_pool_years[1]})...")
    comp_pool = collector.get_pitching_stats(
        comp_pool_years[0],
        comp_pool_years[1],
        min_ip=min_ip
    )

    print(f"   Loaded {len(comp_pool)} pitcher-seasons")

    # Filter comp pool to similar age range (±3 years)
    target_age = target_stats.get('Age', 30)
    age_filtered_pool = comp_pool[
        (comp_pool['Age'] >= target_age - 3) &
        (comp_pool['Age'] <= target_age + 3)
    ].copy()

    print(f"   Filtered to {len(age_filtered_pool)} pitcher-seasons within age range "
          f"({target_age-3} to {target_age+3})")

    # Initialize similarity scorer for pitchers
    print(f"\n3. Calculating similarity scores...")
    scorer = PlayerSimilarityScorer(position_type='pitcher')

    # Get top comps
    top_comps = scorer.get_top_comps(
        target_player=target_stats,
        comparison_players=age_filtered_pool,
        n_comps=n_comps,
        exclude_player=player_name
    )

    # Display results
    print(f"\n{'='*70}")
    print(f"TOP {n_comps} COMPARABLE PITCHERS FOR {player_name.upper()}")
    print(f"{'='*70}\n")

    # Select key columns to display
    display_cols = ['Name', 'Season', 'Age', 'Team', 'IP', 'ERA', 'FIP', 'xFIP',
                   'WHIP', 'K/9', 'BB/9', 'WAR', 'similarity_score']

    # Filter to columns that exist
    display_cols = [col for col in display_cols if col in top_comps.columns]

    for idx, (_, pitcher) in enumerate(top_comps[display_cols].iterrows(), 1):
        print(f"{idx}. {pitcher['Name']} ({int(pitcher['Season'])})")
        print(f"   Similarity Score: {pitcher['similarity_score']:.1f}/100")
        print(f"   Age: {pitcher['Age']:.0f} | "
              f"IP: {pitcher['IP']:.1f}")
        print(f"   ERA: {pitcher.get('ERA', 0):.2f} | "
              f"FIP: {pitcher.get('FIP', 0):.2f} | "
              f"xFIP: {pitcher.get('xFIP', 0):.2f} | "
              f"WHIP: {pitcher.get('WHIP', 0):.2f}")
        print(f"   K/9: {pitcher.get('K/9', 0):.2f} | "
              f"BB/9: {pitcher.get('BB/9', 0):.2f} | "
              f"WAR: {pitcher.get('WAR', 0):.1f}")
        print()

    # Show detailed comparison for top comp
    if len(top_comps) > 0:
        print(f"\n{'='*70}")
        print(f"DETAILED COMPARISON: {player_name} vs {top_comps.iloc[0]['Name']}")
        print(f"{'='*70}\n")

        breakdown = scorer.get_similarity_breakdown(
            target_stats,
            top_comps.iloc[0],
            stat_cols=['Age', 'IP', 'ERA', 'FIP', 'xFIP', 'WHIP', 'K/9', 'BB/9', 'WAR']
        )

        print(f"{'Stat':<10} {'Target':<10} {'Comp':<10} {'Diff':<10} {'% Diff':<10}")
        print(f"{'-'*50}")
        for _, row in breakdown.iterrows():
            print(f"{row['stat']:<10} "
                  f"{row['target_value']:<10.2f} "
                  f"{row['comp_value']:<10.2f} "
                  f"{row['difference']:<10.2f} "
                  f"{row['pct_difference']:<10.1f}%")

    return top_comps


def main():
    """
    Example usage: Find comps for Gerrit Cole based on his 2019 season.
    """

    # Gerrit Cole - 2019 season (age 29, before 2020 FA)
    # Dominant year with Astros: 212.1 IP, 2.50 ERA, 1.90 FIP, 7.4 WAR
    player_name = "Gerrit Cole"
    target_year = 2019  # His platform year before signing with Yankees

    # Use 2010-2018 as comp pool (historical free agents)
    comp_pool_years = (2010, 2018)

    # Find top 5 comps
    comps = find_pitcher_comps(
        player_name=player_name,
        target_year=target_year,
        comp_pool_years=comp_pool_years,
        n_comps=5,
        min_ip=150  # Full-time starters only
    )

    # Save results
    if comps is not None:
        output_dir = Path(__file__).parent.parent / "data" / "processed"
        output_file = output_dir / f"{player_name.replace(' ', '_')}_comps_{target_year}.csv"

        # Save with key columns
        save_cols = ['Name', 'Season', 'Age', 'Team', 'IP', 'ERA', 'FIP', 'xFIP',
                    'WHIP', 'K/9', 'BB/9', 'K%', 'BB%', 'WAR', 'similarity_score']
        save_cols = [col for col in save_cols if col in comps.columns]

        comps[save_cols].to_csv(output_file, index=False)
        print(f"\n{'='*70}")
        print(f"Results saved to: {output_file}")
        print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
