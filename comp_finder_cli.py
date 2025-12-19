#!/usr/bin/env python3
"""
Interactive CLI for finding player comparisons.

Usage:
    python comp_finder_cli.py

Features:
- Interactive prompts for player name, year, and options
- Validates input and provides helpful feedback
- Shows top comps with detailed stats
- Option to save results and generate visualizations
- Can run multiple analyses in one session
"""

import sys
from pathlib import Path
from typing import Optional, Tuple

sys.path.insert(0, str(Path(__file__).parent))

from src.data.collector import BaseballDataCollector
from src.similarity.scorer import PlayerSimilarityScorer
from src.visualization.comp_viz import CompVisualization
import pandas as pd


class CompFinderCLI:
    """Interactive command-line interface for finding player comparisons."""

    def __init__(self):
        self.collector = BaseballDataCollector()
        self.scorer = None  # Will be set based on player type
        self.viz = CompVisualization()
        self.output_dir = Path("data/processed")
        self.viz_dir = self.output_dir / "visualizations"
        self.viz_dir.mkdir(parents=True, exist_ok=True)
        self.player_type = None  # 'batter' or 'pitcher'

    def print_header(self):
        """Print the CLI header."""
        print("\n" + "="*70)
        print("⚾ BASEBALL FREE AGENT COMP FINDER ⚾".center(70))
        print("="*70)
        print()

    def print_section(self, title: str):
        """Print a section divider."""
        print(f"\n{'─'*70}")
        print(f"  {title}")
        print(f"{'─'*70}\n")

    def get_player_type(self) -> Optional[str]:
        """
        Get player type from user.

        Returns:
            'batter', 'pitcher', or None if user wants to quit
        """
        print("Player type:")
        print("  1. Batter (position players)")
        print("  2. Pitcher (starters and relievers)")
        print("  q. Quit")

        choice = input("\n⚾ Choose (1/2/q): ").strip().lower()

        if choice in ['quit', 'exit', 'q']:
            return None
        elif choice in ['1', 'batter', 'b', 'bat']:
            return 'batter'
        elif choice in ['2', 'pitcher', 'p', 'pitch']:
            return 'pitcher'
        else:
            print("❌ Error: Invalid choice. Please enter 1, 2, or q")
            return self.get_player_type()

    def get_player_input(self) -> Optional[str]:
        """
        Get player name from user.

        Returns:
            Player name or None if user wants to quit
        """
        if self.player_type == 'batter':
            print("Enter batter name (or 'quit' to exit)")
            print("Examples: Aaron Judge, Cody Bellinger, Juan Soto")
        else:
            print("Enter pitcher name (or 'quit' to exit)")
            print("Examples: Gerrit Cole, Jacob deGrom, Sandy Alcantara")

        name = input("\n👤 Player: ").strip()

        if name.lower() in ['quit', 'exit', 'q']:
            return None

        if not name:
            print("❌ Error: Player name cannot be empty")
            return self.get_player_input()

        # Basic validation
        if len(name.split()) < 2:
            print(f"⚠️  Warning: '{name}' might not be a full name")
            confirm = input("Continue anyway? (y/n): ").strip().lower()
            if confirm != 'y':
                return self.get_player_input()

        return name

    def get_year_input(self, player_name: str) -> Optional[int]:
        """
        Get season year from user.

        Args:
            player_name: Name of the player for context

        Returns:
            Year or None if user wants to go back
        """
        print(f"\nEnter season year for {player_name}")
        print("Examples: 2022, 2023, 2024")
        print("(or 'back' to change player)")

        year_input = input("\n📅 Year: ").strip()

        if year_input.lower() in ['back', 'b']:
            return None

        try:
            year = int(year_input)
            if year < 1900 or year > 2025:
                print(f"❌ Error: Year {year} is out of valid range (1900-2025)")
                return self.get_year_input(player_name)
            return year
        except ValueError:
            print(f"❌ Error: '{year_input}' is not a valid year")
            return self.get_year_input(player_name)

    def get_comp_pool_years(self, target_year: int) -> Tuple[int, int]:
        """
        Get comparison pool year range from user.

        Args:
            target_year: Year of target player's season

        Returns:
            Tuple of (start_year, end_year)
        """
        print(f"\nComparison pool year range")
        print(f"(Target year: {target_year})")
        print(f"\nRecommended ranges:")
        print(f"  Recent history:  {target_year - 8} to {target_year - 1}")
        print(f"  Extended:        {target_year - 13} to {target_year - 1}")
        print(f"  Full database:   2000 to {target_year - 1}")

        use_default = input(f"\nUse recent history ({target_year - 8} to {target_year - 1})? (y/n): ").strip().lower()

        if use_default == 'y':
            return (target_year - 8, target_year - 1)

        # Custom range
        while True:
            try:
                start = input(f"Start year (e.g., {target_year - 13}): ").strip()
                start_year = int(start)

                end = input(f"End year (e.g., {target_year - 1}): ").strip()
                end_year = int(end)

                if start_year >= end_year:
                    print("❌ Error: Start year must be before end year")
                    continue

                if end_year >= target_year:
                    print(f"❌ Error: End year must be before target year ({target_year})")
                    continue

                if start_year < 1900 or end_year > 2025:
                    print("❌ Error: Years must be between 1900 and 2025")
                    continue

                return (start_year, end_year)

            except ValueError:
                print("❌ Error: Please enter valid years")
                continue

    def get_number_of_comps(self) -> int:
        """
        Get number of comps to display.

        Returns:
            Number of comps (1-20)
        """
        print("\nHow many comparable players to show?")
        print("Recommended: 5-10")

        num_input = input("\n🔢 Number of comps (default 5): ").strip()

        if not num_input:
            return 5

        try:
            num = int(num_input)
            if num < 1:
                print("❌ Error: Must show at least 1 comp")
                return self.get_number_of_comps()
            if num > 50:
                print("⚠️  Warning: Showing more than 50 comps is excessive")
                confirm = input("Continue anyway? (y/n): ").strip().lower()
                if confirm != 'y':
                    return self.get_number_of_comps()
            return num
        except ValueError:
            print(f"❌ Error: '{num_input}' is not a valid number")
            return self.get_number_of_comps()

    def get_min_qualification(self) -> int:
        """
        Get minimum qualification threshold (PA for batters, IP for pitchers).

        Returns:
            Minimum qualification value
        """
        if self.player_type == 'batter':
            print("\nMinimum plate appearances for comparison pool")
            print("Options:")
            print("  200 - Include part-time players")
            print("  400 - Regular players (recommended)")
            print("  500 - Full-time players only")

            qual_input = input("\n⚾ Min PA (default 400): ").strip()
            default_val = 400
            min_warn = 50
        else:  # pitcher
            print("\nMinimum innings pitched for comparison pool")
            print("Options:")
            print("  50  - Include relievers and spot starters")
            print("  100 - Regular pitchers (recommended)")
            print("  150 - Full-time starters only")

            qual_input = input("\n⚾ Min IP (default 100): ").strip()
            default_val = 100
            min_warn = 20

        if not qual_input:
            return default_val

        try:
            qual = int(qual_input)
            if qual < min_warn:
                print(f"⚠️  Warning: Very low threshold may include unreliable samples")
                confirm = input("Continue anyway? (y/n): ").strip().lower()
                if confirm != 'y':
                    return self.get_min_qualification()
            return qual
        except ValueError:
            print(f"❌ Error: '{qual_input}' is not a valid number")
            return self.get_min_qualification()

    def display_comps(self, player_name: str, target_year: int,
                     target_stats: pd.Series, comps: pd.DataFrame):
        """
        Display the comparison results.

        Args:
            player_name: Name of target player
            target_year: Target season year
            target_stats: Target player's stats
            comps: DataFrame with comp players
        """
        self.print_section(f"TARGET PLAYER: {player_name.upper()} ({target_year})")

        if self.player_type == 'batter':
            print(f"Age: {target_stats.get('Age', 'N/A'):.0f} | "
                  f"PA: {target_stats.get('PA', 'N/A'):.0f} | "
                  f"Team: {target_stats.get('Team', 'N/A')}")
            print(f"Slash: {target_stats.get('AVG', 0):.3f}/"
                  f"{target_stats.get('OBP', 0):.3f}/"
                  f"{target_stats.get('SLG', 0):.3f}")
            print(f"HR: {target_stats.get('HR', 0):.0f} | "
                  f"SB: {target_stats.get('SB', 0):.0f} | "
                  f"wRC+: {target_stats.get('wRC+', 0):.0f} | "
                  f"WAR: {target_stats.get('WAR', 0):.1f}")
        else:  # pitcher
            print(f"Age: {target_stats.get('Age', 'N/A'):.0f} | "
                  f"IP: {target_stats.get('IP', 'N/A'):.1f} | "
                  f"Team: {target_stats.get('Team', 'N/A')}")
            print(f"ERA: {target_stats.get('ERA', 0):.2f} | "
                  f"FIP: {target_stats.get('FIP', 0):.2f} | "
                  f"xFIP: {target_stats.get('xFIP', 0):.2f} | "
                  f"WHIP: {target_stats.get('WHIP', 0):.2f}")
            print(f"K/9: {target_stats.get('K/9', 0):.2f} | "
                  f"BB/9: {target_stats.get('BB/9', 0):.2f} | "
                  f"WAR: {target_stats.get('WAR', 0):.1f}")

        self.print_section(f"TOP {len(comps)} COMPARABLE PLAYERS")

        for idx, (_, comp) in enumerate(comps.iterrows(), 1):
            print(f"\n{idx}. {comp['Name']} ({int(comp['Season'])})")
            print(f"   {'Similarity Score:':<20} {comp['similarity_score']:.1f}/100")
            print(f"   {'Age:':<20} {comp['Age']:.0f}")
            print(f"   {'Team:':<20} {comp.get('Team', 'N/A')}")

            if self.player_type == 'batter':
                print(f"   {'Slash line:':<20} {comp.get('AVG', 0):.3f}/"
                      f"{comp.get('OBP', 0):.3f}/{comp.get('SLG', 0):.3f}")
                print(f"   {'Power/Speed:':<20} {comp.get('HR', 0):.0f} HR, "
                      f"{comp.get('SB', 0):.0f} SB")
                print(f"   {'Performance:':<20} {comp.get('wRC+', 0):.0f} wRC+, "
                      f"{comp.get('WAR', 0):.1f} WAR")
            else:  # pitcher
                print(f"   {'Ratios:':<20} {comp.get('ERA', 0):.2f} ERA, "
                      f"{comp.get('FIP', 0):.2f} FIP, {comp.get('WHIP', 0):.2f} WHIP")
                print(f"   {'Strikeouts:':<20} {comp.get('K/9', 0):.2f} K/9, "
                      f"{comp.get('BB/9', 0):.2f} BB/9")
                print(f"   {'Performance:':<20} {comp.get('IP', 0):.1f} IP, "
                      f"{comp.get('WAR', 0):.1f} WAR")

        # Show detailed breakdown for top comp
        if len(comps) > 0:
            self.print_section(f"DETAILED BREAKDOWN: {player_name} vs {comps.iloc[0]['Name']}")

            if self.player_type == 'batter':
                stat_cols = ['Age', 'PA', 'AVG', 'OBP', 'SLG', 'HR', 'SB', 'wRC+', 'WAR']
            else:  # pitcher
                stat_cols = ['Age', 'IP', 'ERA', 'FIP', 'xFIP', 'WHIP', 'K/9', 'BB/9', 'WAR']

            breakdown = self.scorer.get_similarity_breakdown(
                target_stats,
                comps.iloc[0],
                stat_cols=stat_cols
            )

            print(f"{'Stat':<10} {'Target':<12} {'Comp':<12} {'Difference':<12} {'% Diff':<10}")
            print("─" * 60)
            for _, row in breakdown.iterrows():
                stat_name = row['stat']
                target_val = row['target_value']
                comp_val = row['comp_value']
                diff = row['difference']
                pct_diff = row['pct_difference']

                # Color code based on difference
                if pct_diff < 5:
                    indicator = "✓"  # Very close
                elif pct_diff < 15:
                    indicator = "~"  # Close
                else:
                    indicator = "!"  # Different

                print(f"{stat_name:<10} {target_val:<12.2f} {comp_val:<12.2f} "
                      f"{diff:>+12.2f} {pct_diff:>8.1f}% {indicator}")

    def save_results(self, player_name: str, target_year: int,
                    target_stats: pd.Series, comps: pd.DataFrame,
                    generate_viz: bool = False) -> bool:
        """
        Save results to files.

        Args:
            player_name: Name of target player
            target_year: Target season year
            target_stats: Target player's stats
            comps: DataFrame with comp players
            generate_viz: Whether to generate visualizations

        Returns:
            True if successful
        """
        player_slug = player_name.replace(' ', '_').lower()

        try:
            # Save CSV
            if self.player_type == 'batter':
                save_cols = ['Name', 'Season', 'Age', 'Team', 'PA', 'AVG', 'OBP', 'SLG',
                            'HR', 'SB', 'BB%', 'K%', 'wRC+', 'WAR', 'similarity_score']
            else:  # pitcher
                save_cols = ['Name', 'Season', 'Age', 'Team', 'IP', 'ERA', 'FIP', 'xFIP',
                            'WHIP', 'K/9', 'BB/9', 'HR/9', 'K%', 'BB%', 'WAR', 'similarity_score']

            save_cols = [c for c in save_cols if c in comps.columns]

            csv_file = self.output_dir / f"{player_slug}_comps_{target_year}.csv"
            comps[save_cols].to_csv(csv_file, index=False)
            print(f"\n✓ Saved comp data to: {csv_file}")

            # Save breakdown for top comp
            if len(comps) > 0:
                if self.player_type == 'batter':
                    breakdown_cols = ['Age', 'PA', 'AVG', 'OBP', 'SLG', 'HR', 'SB',
                                    'BB%', 'K%', 'wRC+', 'WAR']
                else:  # pitcher
                    breakdown_cols = ['Age', 'IP', 'ERA', 'FIP', 'xFIP', 'WHIP',
                                    'K/9', 'BB/9', 'WAR']

                breakdown = self.scorer.get_similarity_breakdown(
                    target_stats,
                    comps.iloc[0],
                    stat_cols=breakdown_cols
                )
                breakdown_file = self.output_dir / f"{player_slug}_top_comp_breakdown_{target_year}.csv"
                breakdown.to_csv(breakdown_file, index=False)
                print(f"✓ Saved breakdown to: {breakdown_file}")

            # Generate visualizations if requested
            if generate_viz:
                print("\n📊 Generating visualizations...")

                # Similarity bar chart
                self.viz.plot_similarity_scores(
                    comps,
                    player_name,
                    n_comps=min(10, len(comps)),
                    save_path=self.viz_dir / f"{player_slug}_similarity_{target_year}.png"
                )
                print(f"✓ Saved similarity chart")

                # Radar chart
                if len(comps) > 0:
                    if self.player_type == 'batter':
                        stat_cols = ['AVG', 'OBP', 'SLG', 'HR', 'SB', 'wRC+', 'WAR']
                    else:  # pitcher
                        stat_cols = ['ERA', 'FIP', 'xFIP', 'WHIP', 'K/9', 'BB/9', 'WAR']

                    stat_cols = [s for s in stat_cols if s in target_stats.index and s in comps.iloc[0].index]

                    self.viz.plot_radar_comparison(
                        target_stats,
                        comps.iloc[0],
                        stat_cols,
                        player_name,
                        f"{comps.iloc[0]['Name']} ({int(comps.iloc[0]['Season'])})",
                        save_path=self.viz_dir / f"{player_slug}_radar_{target_year}.png"
                    )
                    print(f"✓ Saved radar chart")

                # Interactive dashboard
                dashboard = self.viz.create_interactive_comp_dashboard(
                    target_stats,
                    comps,
                    player_name,
                    n_comps=min(10, len(comps))
                )
                dashboard.write_html(self.viz_dir / f"{player_slug}_dashboard_{target_year}.html")
                print(f"✓ Saved interactive dashboard")

                print(f"\n📁 All visualizations saved to: {self.viz_dir}")

            return True

        except Exception as e:
            print(f"\n❌ Error saving results: {e}")
            return False

    def find_comps(self, player_name: str, target_year: int,
                  comp_pool_years: Tuple[int, int], n_comps: int, min_qual: int):
        """
        Find and display comparable players.

        Args:
            player_name: Name of target player
            target_year: Target season year
            comp_pool_years: Tuple of (start_year, end_year) for comp pool
            n_comps: Number of comps to find
            min_qual: Minimum qualification (PA for batters, IP for pitchers)
        """
        self.print_section("FETCHING DATA")

        # Initialize scorer with correct player type
        self.scorer = PlayerSimilarityScorer(position_type=self.player_type)

        # Get target player stats
        print(f"1. Fetching {player_name}'s {target_year} stats...")
        target_stats = self.collector.get_player_season_stats(player_name, target_year, self.player_type)

        if target_stats is None:
            print(f"\n❌ Error: Could not find {player_name}'s stats for {target_year}")
            print("\nPossible reasons:")
            print("  - Player name spelling")
            print("  - Player didn't play in that season")
            qual_type = "PA" if self.player_type == 'batter' else "IP"
            print(f"  - Player didn't qualify (check {qual_type} total)")
            return

        print(f"   ✓ Found! Age: {target_stats['Age']:.0f}, "
              f"WAR: {target_stats.get('WAR', 0):.1f}")

        # Get comp pool
        print(f"\n2. Loading comparison pool ({comp_pool_years[0]}-{comp_pool_years[1]})...")
        if self.player_type == 'batter':
            comp_pool = self.collector.get_batting_stats(
                comp_pool_years[0],
                comp_pool_years[1],
                min_pa=min_qual
            )
        else:  # pitcher
            comp_pool = self.collector.get_pitching_stats(
                comp_pool_years[0],
                comp_pool_years[1],
                min_ip=min_qual
            )
        print(f"   ✓ Loaded {len(comp_pool)} player-seasons")

        # Filter by age
        target_age = target_stats['Age']
        age_filtered = comp_pool[
            (comp_pool['Age'] >= target_age - 3) &
            (comp_pool['Age'] <= target_age + 3)
        ].copy()

        print(f"   ✓ Filtered to {len(age_filtered)} players age {target_age-3:.0f}-{target_age+3:.0f}")

        if len(age_filtered) == 0:
            print("\n❌ Error: No players found in age range")
            print("Try widening the comparison pool year range")
            return

        # Find comps
        print(f"\n3. Calculating similarity scores...")
        comps = self.scorer.get_top_comps(
            target_player=target_stats,
            comparison_players=age_filtered,
            n_comps=n_comps,
            exclude_player=player_name
        )
        print(f"   ✓ Found top {n_comps} comps")

        # Display results
        self.display_comps(player_name, target_year, target_stats, comps)

        # Ask about saving
        self.print_section("SAVE RESULTS")
        save = input("\nSave results to CSV? (y/n): ").strip().lower()
        generate_viz = False

        if save == 'y':
            viz_input = input("Generate visualizations? (y/n): ").strip().lower()
            generate_viz = (viz_input == 'y')

            self.save_results(player_name, target_year, target_stats, comps, generate_viz)

    def run(self):
        """Run the interactive CLI."""
        self.print_header()

        while True:
            # Get player type
            self.player_type = self.get_player_type()
            if self.player_type is None:
                print("\n👋 Thanks for using Comp Finder! Goodbye.\n")
                break

            # Get player name
            player_name = self.get_player_input()
            if player_name is None:
                print("\n👋 Thanks for using Comp Finder! Goodbye.\n")
                break

            # Get year
            target_year = self.get_year_input(player_name)
            if target_year is None:
                continue  # Go back to player type selection

            # Get comp pool range
            comp_pool_years = self.get_comp_pool_years(target_year)

            # Get number of comps
            n_comps = self.get_number_of_comps()

            # Get min qualification
            min_qual = self.get_min_qualification()

            # Find and display comps
            try:
                self.find_comps(player_name, target_year, comp_pool_years, n_comps, min_qual)
            except Exception as e:
                print(f"\n❌ Error during analysis: {e}")
                import traceback
                traceback.print_exc()

            # Continue?
            print("\n" + "="*70)
            continue_input = input("\nAnalyze another player? (y/n): ").strip().lower()
            if continue_input != 'y':
                print("\n👋 Thanks for using Comp Finder! Goodbye.\n")
                break


def main():
    """Main entry point."""
    cli = CompFinderCLI()
    cli.run()


if __name__ == "__main__":
    main()
