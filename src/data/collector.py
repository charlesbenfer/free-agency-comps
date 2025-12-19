import pandas as pd
import numpy as np
from datetime import datetime
from pathlib import Path
import pickle
from typing import Optional, List, Dict
import warnings
import time
warnings.filterwarnings('ignore')

try:
    from pybaseball import batting_stats, pitching_stats, playerid_lookup, cache
except ImportError:
    print("pybaseball not installed. Install with: pip install pybaseball")
    raise


class BaseballDataCollector:
    """
    Collects and manages baseball statistics data from various sources.
    Primary source: pybaseball (FanGraphs, Baseball Reference)
    """

    def __init__(self, cache_dir: str = "data/cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cache.enable()

    def get_batting_stats(self, start_year: int, end_year: int,
                         min_pa: int = 200) -> pd.DataFrame:
        """
        Fetch batting statistics for a range of years.
        For large ranges, fetches in chunks to avoid FanGraphs timeouts.

        Args:
            start_year: Starting year
            end_year: Ending year
            min_pa: Minimum plate appearances to include

        Returns:
            DataFrame with batting statistics
        """
        cache_file = self.cache_dir / f"batting_{start_year}_{end_year}_{min_pa}.pkl"

        if cache_file.exists():
            print(f"Loading cached batting data from {cache_file}")
            return pd.read_pickle(cache_file)

        # For large date ranges (>5 years), fetch in chunks to avoid timeouts
        year_range = end_year - start_year + 1
        chunk_size = 5  # Fetch 5 years at a time

        if year_range > chunk_size:
            print(f"Fetching batting stats from {start_year} to {end_year} in chunks...")
            all_data = []

            for chunk_start in range(start_year, end_year + 1, chunk_size):
                chunk_end = min(chunk_start + chunk_size - 1, end_year)
                print(f"  Fetching {chunk_start}-{chunk_end}...")

                try:
                    chunk_data = batting_stats(chunk_start, chunk_end, qual=min_pa)
                    if chunk_data is not None and not chunk_data.empty:
                        all_data.append(chunk_data)
                    # Small delay to avoid overwhelming the server
                    time.sleep(1)
                except Exception as e:
                    print(f"  Warning: Failed to fetch {chunk_start}-{chunk_end}: {e}")
                    continue

            if not all_data:
                raise ValueError(f"Failed to fetch any data for {start_year}-{end_year}")

            data = pd.concat(all_data, ignore_index=True)
            print(f"  Successfully fetched {len(data)} player-seasons")
        else:
            print(f"Fetching batting stats from {start_year} to {end_year}...")
            data = batting_stats(start_year, end_year, qual=min_pa)

        data.to_pickle(cache_file)
        return data

    def get_pitching_stats(self, start_year: int, end_year: int,
                          min_ip: int = 50) -> pd.DataFrame:
        """
        Fetch pitching statistics for a range of years.
        For large ranges, fetches in chunks to avoid FanGraphs timeouts.

        Args:
            start_year: Starting year
            end_year: Ending year
            min_ip: Minimum innings pitched to include

        Returns:
            DataFrame with pitching statistics
        """
        cache_file = self.cache_dir / f"pitching_{start_year}_{end_year}_{min_ip}.pkl"

        if cache_file.exists():
            print(f"Loading cached pitching data from {cache_file}")
            return pd.read_pickle(cache_file)

        # For large date ranges (>5 years), fetch in chunks to avoid timeouts
        year_range = end_year - start_year + 1
        chunk_size = 5  # Fetch 5 years at a time

        if year_range > chunk_size:
            print(f"Fetching pitching stats from {start_year} to {end_year} in chunks...")
            all_data = []

            for chunk_start in range(start_year, end_year + 1, chunk_size):
                chunk_end = min(chunk_start + chunk_size - 1, end_year)
                print(f"  Fetching {chunk_start}-{chunk_end}...")

                try:
                    chunk_data = pitching_stats(chunk_start, chunk_end, qual=min_ip)
                    if chunk_data is not None and not chunk_data.empty:
                        all_data.append(chunk_data)
                    # Small delay to avoid overwhelming the server
                    time.sleep(1)
                except Exception as e:
                    print(f"  Warning: Failed to fetch {chunk_start}-{chunk_end}: {e}")
                    continue

            if not all_data:
                raise ValueError(f"Failed to fetch any data for {start_year}-{end_year}")

            data = pd.concat(all_data, ignore_index=True)
            print(f"  Successfully fetched {len(data)} player-seasons")
        else:
            print(f"Fetching pitching stats from {start_year} to {end_year}...")
            data = pitching_stats(start_year, end_year, qual=min_ip)

        data.to_pickle(cache_file)
        return data

    def lookup_player(self, last_name: str, first_name: str = None) -> pd.DataFrame:
        """
        Look up a player's ID and basic info.

        Args:
            last_name: Player's last name
            first_name: Player's first name (optional)

        Returns:
            DataFrame with player information
        """
        if first_name:
            return playerid_lookup(last_name, first_name)
        else:
            return playerid_lookup(last_name)

    def get_player_season_stats(self, player_name: str, year: int,
                               position: str = 'batter') -> Optional[pd.Series]:
        """
        Get a specific player's stats for a given season.

        Args:
            player_name: Player name in "First Last" format
            year: Season year
            position: 'batter' or 'pitcher'

        Returns:
            Series with player's season stats
        """
        parts = player_name.split()
        if len(parts) < 2:
            print(f"Invalid player name format: {player_name}")
            return None

        first_name, last_name = parts[0], parts[-1]

        if position == 'batter':
            stats = self.get_batting_stats(year, year, min_pa=1)
        else:
            stats = self.get_pitching_stats(year, year, min_ip=1)

        # Try to match player name
        if 'Name' in stats.columns:
            player_stats = stats[stats['Name'].str.lower() == player_name.lower()]
            if not player_stats.empty:
                return player_stats.iloc[0]

        # Fallback: try partial matching
        name_mask = (
            stats['Name'].str.lower().str.contains(first_name.lower()) &
            stats['Name'].str.lower().str.contains(last_name.lower())
        )
        player_stats = stats[name_mask]

        if player_stats.empty:
            print(f"Player {player_name} not found in {year} {position} data")
            return None

        return player_stats.iloc[0]

    def get_player_multi_year_stats(self, player_name: str, years: List[int],
                                   position: str = 'batter') -> pd.DataFrame:
        """
        Get a player's stats across multiple seasons.

        Args:
            player_name: Player name in "First Last" format
            years: List of season years
            position: 'batter' or 'pitcher'

        Returns:
            DataFrame with player's stats for each year
        """
        all_stats = []

        for year in years:
            season_stats = self.get_player_season_stats(player_name, year, position)
            if season_stats is not None:
                all_stats.append(season_stats)

        if not all_stats:
            return pd.DataFrame()

        return pd.DataFrame(all_stats)

    def calculate_weighted_recent_stats(self, player_stats: pd.DataFrame,
                                       stat_cols: List[str],
                                       weights: List[float] = [0.5, 0.3, 0.2]) -> Dict[str, float]:
        """
        Calculate weighted average of recent seasons (most recent weighted highest).

        Args:
            player_stats: DataFrame with player's multi-year stats
            stat_cols: List of stat column names to weight
            weights: Weights for most recent N seasons (default: [0.5, 0.3, 0.2])

        Returns:
            Dictionary of weighted stat values
        """
        if player_stats.empty:
            return {}

        # Sort by year, most recent first
        player_stats = player_stats.sort_values('Season', ascending=False)

        # Take only as many seasons as we have weights
        n_seasons = min(len(player_stats), len(weights))
        recent_stats = player_stats.head(n_seasons)
        active_weights = weights[:n_seasons]

        # Normalize weights to sum to 1
        active_weights = np.array(active_weights) / sum(active_weights)

        weighted_stats = {}
        for col in stat_cols:
            if col in recent_stats.columns:
                values = recent_stats[col].values
                # Handle any NaN values
                if np.any(np.isnan(values)):
                    values = np.nan_to_num(values, nan=0.0)
                weighted_stats[f"weighted_{col}"] = np.dot(values, active_weights)

        return weighted_stats
