import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from sklearn.preprocessing import StandardScaler
from scipy.spatial.distance import euclidean


class PlayerSimilarityScorer:
    """
    Calculates similarity scores between players based on multiple dimensions.
    """

    # Default batting stats for similarity comparison
    DEFAULT_BATTING_STATS = [
        'Age', 'PA', 'AVG', 'OBP', 'SLG', 'wOBA', 'wRC+',
        'HR', 'SB', 'BB%', 'K%', 'ISO', 'BABIP', 'WAR'
    ]

    # Default pitching stats for similarity comparison
    DEFAULT_PITCHING_STATS = [
        'Age', 'IP', 'ERA', 'FIP', 'xFIP', 'WHIP',
        'K/9', 'BB/9', 'HR/9', 'K%', 'BB%', 'WAR'
    ]

    # Stat weights for different categories
    DEFAULT_STAT_WEIGHTS = {
        # Core performance
        'WAR': 3.0,
        'wRC+': 2.5,
        'wOBA': 2.5,
        'FIP': 2.5,
        'xFIP': 2.0,

        # Age is critical for comps
        'Age': 2.0,

        # Plate discipline
        'BB%': 1.5,
        'K%': 1.5,

        # Power/Speed
        'HR': 1.5,
        'ISO': 1.5,
        'SB': 1.0,

        # Other stats
        'AVG': 1.0,
        'OBP': 1.5,
        'SLG': 1.5,
        'PA': 1.0,
        'IP': 1.0,
        'BABIP': 0.5,
    }

    def __init__(self, stat_weights: Optional[Dict[str, float]] = None,
                 position_type: str = 'batter'):
        """
        Initialize the similarity scorer.

        Args:
            stat_weights: Custom weights for different stats (optional)
            position_type: 'batter' or 'pitcher'
        """
        self.stat_weights = stat_weights or self.DEFAULT_STAT_WEIGHTS
        self.position_type = position_type

        if position_type == 'batter':
            self.default_stats = self.DEFAULT_BATTING_STATS
        else:
            self.default_stats = self.DEFAULT_PITCHING_STATS

        self.scaler = StandardScaler()

    def calculate_similarity(self, target_player: pd.Series,
                            comparison_players: pd.DataFrame,
                            stat_cols: Optional[List[str]] = None,
                            position_filter: Optional[str] = None) -> pd.DataFrame:
        """
        Calculate similarity scores between target player and comparison pool.

        Args:
            target_player: Series with target player's stats
            comparison_players: DataFrame with potential comp players
            stat_cols: Specific stats to use for comparison (optional)
            position_filter: Filter comps by position (optional)

        Returns:
            DataFrame with similarity scores, sorted by most similar
        """
        if stat_cols is None:
            # Use stats that exist in both target and comparison data
            stat_cols = [col for col in self.default_stats
                        if col in target_player.index and col in comparison_players.columns]

        if not stat_cols:
            raise ValueError("No valid stat columns found for comparison")

        # Filter by position if specified
        if position_filter and 'Pos' in comparison_players.columns:
            comparison_players = comparison_players[
                comparison_players['Pos'].str.contains(position_filter, na=False)
            ].copy()

        # Extract stat values
        target_stats = target_player[stat_cols].values.astype(float)
        comp_stats = comparison_players[stat_cols].values.astype(float)

        # Handle missing values
        target_stats = np.nan_to_num(target_stats, nan=0.0)
        comp_stats = np.nan_to_num(comp_stats, nan=0.0)

        # Standardize stats
        all_stats = np.vstack([target_stats.reshape(1, -1), comp_stats])
        all_stats_scaled = self.scaler.fit_transform(all_stats)

        target_scaled = all_stats_scaled[0]
        comp_scaled = all_stats_scaled[1:]

        # Apply weights
        weights = np.array([self.stat_weights.get(col, 1.0) for col in stat_cols])
        weights = weights / weights.sum()  # Normalize

        # Calculate weighted Euclidean distances
        weighted_target = target_scaled * np.sqrt(weights)
        weighted_comps = comp_scaled * np.sqrt(weights)

        distances = np.array([
            euclidean(weighted_target, weighted_comp)
            for weighted_comp in weighted_comps
        ])

        # Convert distances to similarity scores (0-100 scale)
        # Lower distance = higher similarity
        max_dist = distances.max() if distances.max() > 0 else 1
        similarity_scores = 100 * (1 - distances / max_dist)

        # Create results DataFrame
        results = comparison_players.copy()
        results['similarity_score'] = similarity_scores
        results['distance'] = distances

        # Calculate component similarities for interpretability
        for col in stat_cols:
            target_val = target_player[col]
            comp_vals = comparison_players[col].values
            pct_diff = np.abs((comp_vals - target_val) / (target_val + 1e-6)) * 100
            results[f'{col}_diff_pct'] = pct_diff

        return results.sort_values('similarity_score', ascending=False)

    def get_top_comps(self, target_player: pd.Series,
                     comparison_players: pd.DataFrame,
                     n_comps: int = 5,
                     stat_cols: Optional[List[str]] = None,
                     position_filter: Optional[str] = None,
                     exclude_player: Optional[str] = None) -> pd.DataFrame:
        """
        Get the top N most similar players.

        Args:
            target_player: Series with target player's stats
            comparison_players: DataFrame with potential comp players
            n_comps: Number of top comps to return
            stat_cols: Specific stats to use for comparison
            position_filter: Filter by position
            exclude_player: Player name to exclude (e.g., the target player themselves)

        Returns:
            DataFrame with top N most similar players
        """
        # Exclude target player if name provided
        if exclude_player and 'Name' in comparison_players.columns:
            comparison_players = comparison_players[
                comparison_players['Name'] != exclude_player
            ].copy()

        results = self.calculate_similarity(
            target_player,
            comparison_players,
            stat_cols,
            position_filter
        )

        return results.head(n_comps)

    def get_similarity_breakdown(self, target_player: pd.Series,
                                comp_player: pd.Series,
                                stat_cols: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Get detailed breakdown of similarity by stat category.

        Args:
            target_player: Series with target player's stats
            comp_player: Series with comp player's stats
            stat_cols: Stats to compare

        Returns:
            DataFrame with stat-by-stat comparison
        """
        if stat_cols is None:
            stat_cols = [col for col in self.default_stats
                        if col in target_player.index and col in comp_player.index]

        comparison = []
        for stat in stat_cols:
            target_val = target_player[stat]
            comp_val = comp_player[stat]

            pct_diff = abs((comp_val - target_val) / (target_val + 1e-6)) * 100
            weight = self.stat_weights.get(stat, 1.0)

            comparison.append({
                'stat': stat,
                'target_value': target_val,
                'comp_value': comp_val,
                'difference': comp_val - target_val,
                'pct_difference': pct_diff,
                'weight': weight
            })

        return pd.DataFrame(comparison)
