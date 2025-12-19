"""
Minimal working example: Find top 5 comparable players for a free agent.

This example demonstrates:
1. Loading historical player data
2. Extracting a target player's recent stats
3. Finding similar historical players
4. Displaying similarity scores
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer
import pandas as pd
import numpy as np


def find_player_comps(player_name: str, target_year: int, comp_pool_years: tuple,
                     n_comps: int = 5, min_pa: int = 400):
    """
    Find comparable players for a given free agent.

    Args:
        player_name: Name of target player (e.g., "Cody Bellinger")
        target_year: Year to use for target player's stats
        comp_pool_years: Tuple of (start_year, end_year) for comp pool
        n_comps: Number of comps to return
        min_pa: Minimum plate appearances for comparison pool

    Returns:
        DataFrame with top comparable players
    """
    print(f"\n{'='*70}")
    print(f"Finding comps for {player_name} ({target_year} season)")
    print(f"{'='*70}\n")

    # Initialize data collector
    collector = BaseballDataCollector()

    # Get target player's stats for the specified year
    print(f"1. Fetching {player_name}'s {target_year} stats...")
    target_stats = collector.get_player_season_stats(player_name, target_year, 'batter')

    if target_stats is None:
        print(f"Error: Could not find {player_name}'s stats for {target_year}")
        return None

    print(f"   Found! Age: {target_stats.get('Age', 'N/A')}, "
          f"WAR: {target_stats.get('WAR', 'N/A'):.1f}, "
          f"wRC+: {target_stats.get('wRC+', 'N/A'):.0f}")

    # Get pool of potential comparable players
    print(f"\n2. Fetching comparison pool ({comp_pool_years[0]}-{comp_pool_years[1]})...")
    comp_pool = collector.get_batting_stats(
        comp_pool_years[0],
        comp_pool_years[1],
        min_pa=min_pa
    )

    print(f"   Loaded {len(comp_pool)} player-seasons")

    # Filter comp pool to similar age range (±3 years)
    target_age = target_stats.get('Age', 30)
    age_filtered_pool = comp_pool[
        (comp_pool['Age'] >= target_age - 3) &
        (comp_pool['Age'] <= target_age + 3)
    ].copy()

    print(f"   Filtered to {len(age_filtered_pool)} player-seasons within age range "
          f"({target_age-3} to {target_age+3})")

    # Initialize similarity scorer
    print(f"\n3. Calculating similarity scores...")
    scorer = PlayerSimilarityScorer(position_type='batter')

    # Get top comps
    top_comps = scorer.get_top_comps(
        target_player=target_stats,
        comparison_players=age_filtered_pool,
        n_comps=n_comps,
        exclude_player=player_name
    )

    # Display results
    print(f"\n{'='*70}")
    print(f"TOP {n_comps} COMPARABLE PLAYERS FOR {player_name.upper()}")
    print(f"{'='*70}\n")

    # Select key columns to display
    display_cols = ['Name', 'Season', 'Age', 'Team', 'PA', 'AVG', 'OBP', 'SLG',
                   'HR', 'SB', 'wRC+', 'WAR', 'similarity_score']

    # Filter to columns that exist
    display_cols = [col for col in display_cols if col in top_comps.columns]

    for idx, (_, player) in enumerate(top_comps[display_cols].iterrows(), 1):
        print(f"{idx}. {player['Name']} ({int(player['Season'])})")
        print(f"   Similarity Score: {player['similarity_score']:.1f}/100")
        print(f"   Age: {player['Age']:.0f} | "
              f"PA: {player['PA']:.0f} | "
              f"Slash: {player.get('AVG', 0):.3f}/{player.get('OBP', 0):.3f}/{player.get('SLG', 0):.3f}")
        print(f"   HR: {player.get('HR', 0):.0f} | "
              f"SB: {player.get('SB', 0):.0f} | "
              f"wRC+: {player.get('wRC+', 0):.0f} | "
              f"WAR: {player.get('WAR', 0):.1f}")
        print()

    # Show detailed comparison for top comp
    if len(top_comps) > 0:
        print(f"\n{'='*70}")
        print(f"DETAILED COMPARISON: {player_name} vs {top_comps.iloc[0]['Name']}")
        print(f"{'='*70}\n")

        breakdown = scorer.get_similarity_breakdown(
            target_stats,
            top_comps.iloc[0],
            stat_cols=['Age', 'PA', 'AVG', 'OBP', 'SLG', 'HR', 'SB', 'wRC+', 'WAR']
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
    Example usage: Find comps for Cody Bellinger based on his 2023 season.
    """

    # Cody Bellinger - 2023 season (age 28, before 2024 FA)
    # Had a bounce-back year with Cubs: .307/.356/.525, 26 HR, 20 SB, 4.3 WAR
    player_name = "Cody Bellinger"
    target_year = 2023  # His platform year

    # Use 2010-2022 as comp pool (historical free agents)
    comp_pool_years = (2010, 2022)

    # Find top 5 comps
    comps = find_player_comps(
        player_name=player_name,
        target_year=target_year,
        comp_pool_years=comp_pool_years,
        n_comps=5,
        min_pa=400
    )

    # Save results
    if comps is not None:
        output_dir = Path(__file__).parent.parent / "data" / "processed"
        output_file = output_dir / f"{player_name.replace(' ', '_')}_comps_{target_year}.csv"

        # Save with key columns
        save_cols = ['Name', 'Season', 'Age', 'Team', 'PA', 'AVG', 'OBP', 'SLG',
                    'HR', 'SB', 'BB%', 'K%', 'wRC+', 'WAR', 'similarity_score']
        save_cols = [col for col in save_cols if col in comps.columns]

        comps[save_cols].to_csv(output_file, index=False)
        print(f"\n{'='*70}")
        print(f"Results saved to: {output_file}")
        print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
