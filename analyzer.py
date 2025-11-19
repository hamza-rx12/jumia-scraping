"""
SEO Data Analyzer Module
Handles data analysis, visualization, and report generation
"""

import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict, List
from datetime import datetime


class SEOAnalyzer:
    """Analyzes SEO audit data and generates reports"""

    def __init__(self, output_dir: str = '.'):
        """
        Initialize the analyzer

        Args:
            output_dir: Directory to save output files
        """
        self.output_dir = output_dir

    def create_dataframe(self, scraped_data: List[Dict], validation_results: List[Dict]) -> pd.DataFrame:
        """
        Create a pandas DataFrame from scraped data and validation results

        Args:
            scraped_data: List of scraped page data
            validation_results: List of validation results

        Returns:
            Combined DataFrame
        """
        # Merge scraped data with validation results
        df_scraped = pd.DataFrame(scraped_data)
        df_validation = pd.DataFrame([{
            'url': v['url'],
            'error_count': v['error_count'],
            'warning_count': v['warning_count'],
            'seo_score': v['seo_score'],
            'status': v['status'],
            'error_types': ', '.join([e['type'] for e in v['errors']])
        } for v in validation_results])

        # Merge on URL
        df = pd.merge(df_scraped, df_validation, on='url', how='left')

        return df

    def save_csv_report(self, df: pd.DataFrame, filename: str = 'jumia_audit_seo.csv'):
        """
        Save audit data to CSV file

        Args:
            df: DataFrame to save
            filename: Output filename
        """
        filepath = f"{self.output_dir}/{filename}"
        df.to_csv(filepath, index=False, encoding='utf-8')
        print(f"CSV report saved: {filepath}")

    def create_dashboard(self, df: pd.DataFrame, summary: Dict, filename: str = 'jumia_dashboard.png'):
        """
        Create visual dashboard with multiple charts

        Args:
            df: DataFrame with audit data
            summary: Summary statistics dictionary
            filename: Output filename
        """
        # Create figure with subplots
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Jumia SEO Audit Dashboard', fontsize=20, fontweight='bold')

        # Chart 1: Error Distribution
        self._plot_error_distribution(axes[0, 0], summary)

        # Chart 2: SEO Score Distribution
        self._plot_seo_scores(axes[0, 1], df)

        # Chart 3: Top Problematic Pages
        self._plot_top_problematic_pages(axes[1, 0], df)

        # Chart 4: Metrics Overview
        self._plot_metrics_overview(axes[1, 1], df)

        plt.tight_layout()
        filepath = f"{self.output_dir}/{filename}"
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"Dashboard saved: {filepath}")
        plt.close()

    def _plot_error_distribution(self, ax, summary: Dict):
        """Plot distribution of error types"""
        error_counts = summary.get('error_type_counts', {})

        if not error_counts:
            ax.text(0.5, 0.5, 'No errors found', ha='center', va='center', fontsize=14)
            ax.set_title('Error Type Distribution')
            return

        errors = list(error_counts.keys())
        counts = list(error_counts.values())

        # Clean error names for display
        display_names = [e.replace('_error', '').replace('_', ' ').title() for e in errors]

        colors = ['#e74c3c', '#e67e22', '#f39c12', '#16a085', '#2980b9', '#8e44ad']
        ax.barh(display_names, counts, color=colors[:len(errors)])
        ax.set_xlabel('Number of Pages', fontsize=12)
        ax.set_title('Error Type Distribution', fontsize=14, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)

        # Add count labels
        for i, (name, count) in enumerate(zip(display_names, counts)):
            ax.text(count, i, f' {count}', va='center', fontsize=10)

    def _plot_seo_scores(self, ax, df: pd.DataFrame):
        """Plot SEO score distribution"""
        scores = df['seo_score'].dropna()

        if len(scores) == 0:
            ax.text(0.5, 0.5, 'No scores available', ha='center', va='center', fontsize=14)
            ax.set_title('SEO Score Distribution')
            return

        # Create bins
        bins = [0, 40, 60, 80, 100]
        labels = ['Poor (0-40)', 'Fair (40-60)', 'Good (60-80)', 'Excellent (80-100)']
        colors = ['#e74c3c', '#f39c12', '#f1c40f', '#2ecc71']

        score_counts = pd.cut(scores, bins=bins, labels=labels).value_counts()

        ax.pie(score_counts.values, labels=score_counts.index, autopct='%1.1f%%',
               colors=colors, startangle=90)
        ax.set_title('SEO Score Distribution', fontsize=14, fontweight='bold')

    def _plot_top_problematic_pages(self, ax, df: pd.DataFrame):
        """Plot top 10 most problematic pages"""
        top_issues = df.nlargest(10, 'error_count')[['url', 'error_count']]

        if len(top_issues) == 0 or top_issues['error_count'].sum() == 0:
            ax.text(0.5, 0.5, 'No problematic pages', ha='center', va='center', fontsize=14)
            ax.set_title('Top Problematic Pages')
            return

        # Shorten URLs for display
        top_issues['short_url'] = top_issues['url'].apply(
            lambda x: '...' + x[-40:] if len(x) > 40 else x
        )

        colors_gradient = plt.cm.Reds(top_issues['error_count'] / top_issues['error_count'].max())
        ax.barh(range(len(top_issues)), top_issues['error_count'], color=colors_gradient)
        ax.set_yticks(range(len(top_issues)))
        ax.set_yticklabels(top_issues['short_url'], fontsize=8)
        ax.set_xlabel('Number of Errors', fontsize=12)
        ax.set_title('Top 10 Most Problematic Pages', fontsize=14, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)

    def _plot_metrics_overview(self, ax, df: pd.DataFrame):
        """Plot overview of key metrics"""
        metrics = {
            'Avg Title Length': df['title_length'].mean(),
            'Avg Meta Desc Length': df['meta_description_length'].mean(),
            'Avg H2 Count': df['h2_count'].mean(),
            'Avg Word Count': df['content_word_count'].mean(),
            'Avg Images': df['total_images'].mean(),
            '% Pages with Errors': (df['error_count'] > 0).sum() / len(df) * 100
        }

        metric_names = list(metrics.keys())
        metric_values = list(metrics.values())

        # Normalize values for better visualization
        ax.bar(range(len(metrics)), metric_values, color='#3498db', alpha=0.7)
        ax.set_xticks(range(len(metrics)))
        ax.set_xticklabels(metric_names, rotation=45, ha='right', fontsize=9)
        ax.set_ylabel('Value', fontsize=12)
        ax.set_title('Key Metrics Overview', fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)

        # Add value labels
        for i, (name, value) in enumerate(zip(metric_names, metric_values)):
            ax.text(i, value, f'{value:.1f}', ha='center', va='bottom', fontsize=9)

    def generate_executive_summary(self, summary: Dict, df: pd.DataFrame,
                                   filename: str = 'jumia_executive_summary.txt'):
        """
        Generate executive summary report

        Args:
            summary: Summary statistics
            df: DataFrame with audit data
            filename: Output filename
        """
        filepath = f"{self.output_dir}/{filename}"

        # Identify top issues
        error_types = summary.get('error_type_counts', {})
        top_errors = sorted(error_types.items(), key=lambda x: x[1], reverse=True)[:3]

        # Calculate percentages
        pages_total = summary['total_pages']
        pages_with_errors = summary['pages_with_errors']
        error_percentage = (pages_with_errors / pages_total * 100) if pages_total > 0 else 0

        summary_text = f"""
JUMIA MOROCCO SEO AUDIT - EXECUTIVE SUMMARY
{'=' * 60}
Report Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

OVERVIEW
--------
Total Pages Analyzed: {pages_total}
Pages with SEO Errors: {pages_with_errors} ({error_percentage:.1f}%)
Pages Passed: {summary['pages_passed']} ({summary['pass_rate']:.1f}%)
Average SEO Score: {summary['average_seo_score']}/100

Total Errors Identified: {summary['total_errors']}
Total Warnings: {summary['total_warnings']}

TOP ISSUES IDENTIFIED
---------------------
"""

        # Add top errors
        for i, (error_type, count) in enumerate(top_errors, 1):
            error_name = error_type.replace('_error', '').replace('_', ' ').title()
            percentage = (count / pages_total * 100)
            summary_text += f"{i}. {error_name}: {count} pages ({percentage:.1f}%)\n"

        # Add key findings
        summary_text += f"""
KEY FINDINGS
------------
- Average title length: {df['title_length'].mean():.0f} characters
- Average meta description length: {df['meta_description_length'].mean():.0f} characters
- Average content word count: {df['content_word_count'].mean():.0f} words
- Pages missing proper H1 structure: {error_types.get('h1_error', 0)}
- Pages with insufficient H2 tags: {error_types.get('h2_error', 0)}
- Pages with image ALT issues: {error_types.get('alt_error', 0)}

PRIORITY ACTIONS
---------------
1. Fix meta description issues on {error_types.get('meta_error', 0)} pages (high priority)
2. Optimize title tags on {error_types.get('title_error', 0)} pages
3. Add missing ALT attributes to images
4. Enhance content depth on pages with word count below 150
5. Restructure heading hierarchy (H1 and H2 tags)

RECOMMENDATIONS
--------------
- Implement automated SEO checks in content management workflow
- Create SEO templates for product pages
- Train content team on SEO best practices
- Schedule monthly SEO audits to track improvements
- Consider implementing structured data markup for better SERP visibility

This audit provides a baseline for SEO improvements. Addressing these issues
systematically will improve organic search visibility and user experience.
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(summary_text)

        print(f"Executive summary saved: {filepath}")

    def create_interactive_dashboard(self, df: pd.DataFrame, summary: Dict,
                                     filename: str = 'jumia_interactive_dashboard.html'):
        """
        Create interactive Plotly dashboard

        Args:
            df: DataFrame with audit data
            summary: Summary statistics
            filename: Output filename
        """
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Error Type Distribution', 'SEO Score Distribution',
                          'Content Metrics', 'Overall Statistics'),
            specs=[[{'type': 'bar'}, {'type': 'pie'}],
                   [{'type': 'scatter'}, {'type': 'bar'}]]
        )

        # Chart 1: Error distribution
        error_counts = summary.get('error_type_counts', {})
        if error_counts:
            errors = [e.replace('_error', '').replace('_', ' ').title() for e in error_counts.keys()]
            counts = list(error_counts.values())

            fig.add_trace(
                go.Bar(x=counts, y=errors, orientation='h', name='Errors',
                      marker=dict(color='#e74c3c')),
                row=1, col=1
            )

        # Chart 2: SEO Score pie
        scores = df['seo_score'].dropna()
        if len(scores) > 0:
            bins = [0, 40, 60, 80, 100]
            labels = ['Poor', 'Fair', 'Good', 'Excellent']
            score_counts = pd.cut(scores, bins=bins, labels=labels).value_counts()

            fig.add_trace(
                go.Pie(labels=score_counts.index, values=score_counts.values,
                      marker=dict(colors=['#e74c3c', '#f39c12', '#f1c40f', '#2ecc71'])),
                row=1, col=2
            )

        # Chart 3: Content metrics scatter
        fig.add_trace(
            go.Scatter(x=df['content_word_count'], y=df['seo_score'],
                      mode='markers', name='Word Count vs Score',
                      marker=dict(size=8, color=df['error_count'],
                                colorscale='Reds', showscale=True)),
            row=2, col=1
        )

        # Chart 4: Overall stats
        stats_labels = ['Total Pages', 'Pages Passed', 'Pages with Errors', 'Total Errors']
        stats_values = [summary['total_pages'], summary['pages_passed'],
                       summary['pages_with_errors'], summary['total_errors']]

        fig.add_trace(
            go.Bar(x=stats_labels, y=stats_values, name='Statistics',
                  marker=dict(color=['#3498db', '#2ecc71', '#e74c3c', '#e67e22'])),
            row=2, col=2
        )

        # Update layout
        fig.update_layout(
            title_text='Jumia SEO Audit - Interactive Dashboard',
            showlegend=False,
            height=800
        )

        filepath = f"{self.output_dir}/{filename}"
        fig.write_html(filepath)
        print(f"Interactive dashboard saved: {filepath}")
