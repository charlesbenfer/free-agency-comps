import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Optional, Tuple
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


class CompVisualization:
    """
    Visualization tools for player comparison analysis.
    """

    def __init__(self, style: str = 'seaborn-v0_8-darkgrid'):
        """Initialize with matplotlib style."""
        try:
            plt.style.use(style)
        except:
            plt.style.use('default')

        sns.set_palette("husl")
        self.colors = sns.color_palette("husl", 10)

    def plot_similarity_scores(self, comps_df: pd.DataFrame,
                              target_player: str,
                              n_comps: int = 10,
                              save_path: Optional[str] = None) -> plt.Figure:
        """
        Create bar chart of similarity scores for top comps.

        Args:
            comps_df: DataFrame with comp players and similarity scores
            target_player: Name of target player
            n_comps: Number of comps to display
            save_path: Path to save figure (optional)

        Returns:
            matplotlib Figure
        """
        top_comps = comps_df.head(n_comps).copy()

        # Create player labels with year
        top_comps['label'] = top_comps.apply(
            lambda x: f"{x['Name']} ({int(x['Season'])})", axis=1
        )

        fig, ax = plt.subplots(figsize=(12, 8))

        # Create horizontal bar chart
        bars = ax.barh(
            range(len(top_comps)),
            top_comps['similarity_score'],
            color=self.colors[:len(top_comps)]
        )

        ax.set_yticks(range(len(top_comps)))
        ax.set_yticklabels(top_comps['label'])
        ax.set_xlabel('Similarity Score', fontsize=12)
        ax.set_title(f'Top {n_comps} Comparable Players for {target_player}',
                    fontsize=14, fontweight='bold')
        ax.set_xlim(0, 100)

        # Add value labels on bars
        for i, (idx, row) in enumerate(top_comps.iterrows()):
            ax.text(row['similarity_score'] + 1, i,
                   f"{row['similarity_score']:.1f}",
                   va='center', fontsize=10)

        # Invert y-axis so best comp is on top
        ax.invert_yaxis()

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        return fig

    def plot_radar_comparison(self, target_stats: pd.Series,
                             comp_stats: pd.Series,
                             stat_cols: List[str],
                             target_name: str,
                             comp_name: str,
                             save_path: Optional[str] = None) -> plt.Figure:
        """
        Create radar chart comparing target player to a comp.

        Args:
            target_stats: Series with target player stats
            comp_stats: Series with comp player stats
            stat_cols: List of stats to include
            target_name: Name of target player
            comp_name: Name of comp player
            save_path: Path to save figure

        Returns:
            matplotlib Figure
        """
        # Normalize stats to 0-1 scale for each stat
        stats_data = []
        for stat in stat_cols:
            target_val = target_stats.get(stat, 0)
            comp_val = comp_stats.get(stat, 0)

            # Normalize to 0-1 based on max value
            max_val = max(target_val, comp_val)
            if max_val > 0:
                stats_data.append({
                    'stat': stat,
                    'target': target_val / max_val,
                    'comp': comp_val / max_val
                })

        if not stats_data:
            return None

        # Number of variables
        num_vars = len(stats_data)
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        angles += angles[:1]  # Complete the circle

        # Get values
        target_values = [d['target'] for d in stats_data]
        comp_values = [d['comp'] for d in stats_data]
        labels = [d['stat'] for d in stats_data]

        target_values += target_values[:1]
        comp_values += comp_values[:1]

        # Create plot
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))

        # Plot data
        ax.plot(angles, target_values, 'o-', linewidth=2, label=target_name,
               color=self.colors[0])
        ax.fill(angles, target_values, alpha=0.25, color=self.colors[0])

        ax.plot(angles, comp_values, 'o-', linewidth=2, label=comp_name,
               color=self.colors[1])
        ax.fill(angles, comp_values, alpha=0.25, color=self.colors[1])

        # Set labels
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(labels, fontsize=11)
        ax.set_ylim(0, 1)
        ax.set_title(f'{target_name} vs {comp_name}',
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
        ax.grid(True)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        return fig

    def plot_stat_comparison_bars(self, target_stats: pd.Series,
                                  comps_df: pd.DataFrame,
                                  stat_cols: List[str],
                                  target_name: str,
                                  n_comps: int = 5,
                                  save_path: Optional[str] = None) -> plt.Figure:
        """
        Create grouped bar charts comparing stats across target and comps.

        Args:
            target_stats: Series with target player stats
            comps_df: DataFrame with comp players
            stat_cols: Stats to compare
            target_name: Name of target player
            n_comps: Number of comps to include
            save_path: Path to save figure

        Returns:
            matplotlib Figure
        """
        top_comps = comps_df.head(n_comps)

        # Prepare data
        n_stats = len(stat_cols)
        n_cols = 3
        n_rows = (n_stats + n_cols - 1) // n_cols

        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 4 * n_rows))
        axes = axes.flatten() if n_stats > 1 else [axes]

        for idx, stat in enumerate(stat_cols):
            ax = axes[idx]

            # Get values
            target_val = target_stats.get(stat, 0)
            comp_vals = top_comps[stat].values if stat in top_comps.columns else []

            # Create labels
            comp_labels = [f"{row['Name'][:10]}..." if len(row['Name']) > 10 else row['Name']
                          for _, row in top_comps.iterrows()]

            # Plot
            x_pos = np.arange(len(comp_labels) + 1)
            values = [target_val] + list(comp_vals)
            colors_list = ['red'] + [self.colors[i % len(self.colors)]
                                    for i in range(len(comp_vals))]

            bars = ax.bar(x_pos, values, color=colors_list, alpha=0.7)

            # Customize
            ax.set_xticks(x_pos)
            ax.set_xticklabels([target_name[:10]] + comp_labels, rotation=45, ha='right')
            ax.set_ylabel(stat, fontsize=11)
            ax.set_title(f'{stat} Comparison', fontsize=12, fontweight='bold')
            ax.grid(axis='y', alpha=0.3)

            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}',
                       ha='center', va='bottom', fontsize=9)

        # Hide extra subplots
        for idx in range(n_stats, len(axes)):
            axes[idx].set_visible(False)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        return fig

    def create_interactive_comp_dashboard(self, target_stats: pd.Series,
                                         comps_df: pd.DataFrame,
                                         target_name: str,
                                         n_comps: int = 10) -> go.Figure:
        """
        Create interactive Plotly dashboard for comp analysis.

        Args:
            target_stats: Target player stats
            comps_df: Comps DataFrame
            target_name: Target player name
            n_comps: Number of comps to show

        Returns:
            Plotly Figure
        """
        top_comps = comps_df.head(n_comps)

        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Similarity Scores', 'WAR Comparison',
                          'Age Distribution', 'wRC+ Comparison'),
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "scatter"}, {"type": "bar"}]]
        )

        # 1. Similarity scores
        fig.add_trace(
            go.Bar(
                y=[f"{row['Name']} ({int(row['Season'])})"
                   for _, row in top_comps.iterrows()],
                x=top_comps['similarity_score'],
                orientation='h',
                marker=dict(color=top_comps['similarity_score'],
                          colorscale='Viridis'),
                text=top_comps['similarity_score'].round(1),
                textposition='auto',
                name='Similarity'
            ),
            row=1, col=1
        )

        # 2. WAR comparison
        if 'WAR' in top_comps.columns:
            target_war = target_stats.get('WAR', 0)
            comp_wars = [target_war] + top_comps['WAR'].tolist()
            comp_names = [target_name] + [f"{row['Name']}" for _, row in top_comps.iterrows()]

            fig.add_trace(
                go.Bar(
                    x=comp_names,
                    y=comp_wars,
                    marker=dict(color=['red'] + ['blue'] * len(top_comps)),
                    text=[f"{w:.1f}" for w in comp_wars],
                    textposition='auto',
                    name='WAR'
                ),
                row=1, col=2
            )

        # 3. Age distribution
        if 'Age' in top_comps.columns:
            fig.add_trace(
                go.Scatter(
                    x=top_comps['Age'],
                    y=top_comps['WAR'],
                    mode='markers+text',
                    text=[row['Name'][:8] for _, row in top_comps.iterrows()],
                    textposition='top center',
                    marker=dict(size=top_comps['similarity_score']/5,
                              color=top_comps['similarity_score'],
                              colorscale='Viridis',
                              showscale=True),
                    name='Comps'
                ),
                row=2, col=1
            )

            # Add target player
            fig.add_trace(
                go.Scatter(
                    x=[target_stats.get('Age', 0)],
                    y=[target_stats.get('WAR', 0)],
                    mode='markers+text',
                    text=[target_name],
                    textposition='top center',
                    marker=dict(size=15, color='red', symbol='star'),
                    name=target_name
                ),
                row=2, col=1
            )

        # 4. wRC+ comparison
        if 'wRC+' in top_comps.columns:
            target_wrc = target_stats.get('wRC+', 0)
            comp_wrcs = [target_wrc] + top_comps['wRC+'].tolist()
            comp_names = [target_name] + [f"{row['Name']}" for _, row in top_comps.iterrows()]

            fig.add_trace(
                go.Bar(
                    x=comp_names,
                    y=comp_wrcs,
                    marker=dict(color=['red'] + ['green'] * len(top_comps)),
                    text=[f"{w:.0f}" for w in comp_wrcs],
                    textposition='auto',
                    name='wRC+'
                ),
                row=2, col=2
            )

        # Update layout
        fig.update_layout(
            title_text=f"Comparable Player Analysis: {target_name}",
            showlegend=False,
            height=800,
            width=1400
        )

        fig.update_xaxes(title_text="Similarity Score", row=1, col=1)
        fig.update_xaxes(title_text="Player", row=1, col=2, tickangle=45)
        fig.update_xaxes(title_text="Age", row=2, col=1)
        fig.update_xaxes(title_text="Player", row=2, col=2, tickangle=45)

        fig.update_yaxes(title_text="Player", row=1, col=1)
        fig.update_yaxes(title_text="WAR", row=1, col=2)
        fig.update_yaxes(title_text="WAR", row=2, col=1)
        fig.update_yaxes(title_text="wRC+", row=2, col=2)

        return fig
