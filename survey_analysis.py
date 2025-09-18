"""
First Class Survey Analysis Tool

A comprehensive survey analysis framework for processing, analyzing, and visualizing survey data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from typing import Dict, List, Optional, Tuple, Union
import warnings

warnings.filterwarnings('ignore')

class SurveyAnalyzer:
    """
    A comprehensive survey analysis class that provides methods for loading,
    processing, analyzing, and visualizing survey data.
    """
    
    def __init__(self):
        """Initialize the SurveyAnalyzer."""
        self.data = None
        self.metadata = {}
        
    def load_data(self, file_path: str, **kwargs) -> pd.DataFrame:
        """
        Load survey data from various file formats.
        
        Args:
            file_path: Path to the data file
            **kwargs: Additional arguments for pandas read functions
            
        Returns:
            DataFrame containing the survey data
        """
        file_extension = file_path.lower().split('.')[-1]
        
        if file_extension == 'csv':
            self.data = pd.read_csv(file_path, **kwargs)
        elif file_extension in ['xlsx', 'xls']:
            self.data = pd.read_excel(file_path, **kwargs)
        elif file_extension == 'json':
            self.data = pd.read_json(file_path, **kwargs)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
            
        print(f"Data loaded successfully: {self.data.shape[0]} rows, {self.data.shape[1]} columns")
        return self.data
    
    def get_summary_stats(self) -> Dict:
        """
        Generate comprehensive summary statistics for the survey data.
        
        Returns:
            Dictionary containing summary statistics
        """
        if self.data is None:
            raise ValueError("No data loaded. Please load data first.")
            
        summary = {
            'total_responses': len(self.data),
            'total_questions': len(self.data.columns),
            'missing_values': self.data.isnull().sum().to_dict(),
            'completion_rate': (1 - self.data.isnull().sum() / len(self.data)).to_dict(),
            'numeric_columns': list(self.data.select_dtypes(include=[np.number]).columns),
            'categorical_columns': list(self.data.select_dtypes(include=['object']).columns)
        }
        
        # Add descriptive statistics for numeric columns
        if summary['numeric_columns']:
            summary['descriptive_stats'] = self.data[summary['numeric_columns']].describe().to_dict()
            
        return summary
    
    def analyze_responses(self, column: str, response_type: str = 'auto') -> Dict:
        """
        Analyze responses for a specific survey question/column.
        
        Args:
            column: Column name to analyze
            response_type: Type of analysis ('likert', 'categorical', 'numeric', 'auto')
            
        Returns:
            Dictionary containing analysis results
        """
        if self.data is None:
            raise ValueError("No data loaded. Please load data first.")
            
        if column not in self.data.columns:
            raise ValueError(f"Column '{column}' not found in data.")
            
        col_data = self.data[column].dropna()
        
        if response_type == 'auto':
            if pd.api.types.is_numeric_dtype(col_data):
                response_type = 'numeric'
            else:
                response_type = 'categorical'
        
        results = {
            'column': column,
            'response_type': response_type,
            'total_responses': len(col_data),
            'response_rate': len(col_data) / len(self.data) * 100
        }
        
        if response_type in ['categorical', 'likert']:
            value_counts = col_data.value_counts()
            results.update({
                'frequency_distribution': value_counts.to_dict(),
                'percentages': (value_counts / len(col_data) * 100).to_dict(),
                'mode': col_data.mode().iloc[0] if not col_data.mode().empty else None
            })
            
        elif response_type == 'numeric':
            results.update({
                'mean': float(col_data.mean()),
                'median': float(col_data.median()),
                'std_dev': float(col_data.std()),
                'min': float(col_data.min()),
                'max': float(col_data.max()),
                'quartiles': {
                    'Q1': float(col_data.quantile(0.25)),
                    'Q2': float(col_data.quantile(0.5)),
                    'Q3': float(col_data.quantile(0.75))
                }
            })
            
        return results
    
    def create_visualization(self, column: str, chart_type: str = 'auto', 
                           figsize: Tuple[int, int] = (10, 6)) -> plt.Figure:
        """
        Create visualizations for survey data.
        
        Args:
            column: Column to visualize
            chart_type: Type of chart ('bar', 'pie', 'histogram', 'box', 'auto')
            figsize: Figure size tuple
            
        Returns:
            Matplotlib figure object
        """
        if self.data is None:
            raise ValueError("No data loaded. Please load data first.")
            
        if column not in self.data.columns:
            raise ValueError(f"Column '{column}' not found in data.")
            
        fig, ax = plt.subplots(figsize=figsize)
        col_data = self.data[column].dropna()
        
        if chart_type == 'auto':
            if pd.api.types.is_numeric_dtype(col_data):
                chart_type = 'histogram'
            else:
                chart_type = 'bar'
        
        if chart_type == 'bar':
            value_counts = col_data.value_counts()
            ax.bar(range(len(value_counts)), value_counts.values)
            ax.set_xticks(range(len(value_counts)))
            ax.set_xticklabels(value_counts.index, rotation=45, ha='right')
            ax.set_ylabel('Frequency')
            
        elif chart_type == 'pie':
            value_counts = col_data.value_counts()
            ax.pie(value_counts.values, labels=value_counts.index, autopct='%1.1f%%')
            
        elif chart_type == 'histogram':
            ax.hist(col_data, bins=20, edgecolor='black', alpha=0.7)
            ax.set_xlabel(column)
            ax.set_ylabel('Frequency')
            
        elif chart_type == 'box':
            ax.boxplot(col_data)
            ax.set_ylabel(column)
            
        ax.set_title(f'{chart_type.title()} Chart: {column}')
        plt.tight_layout()
        return fig
    
    def correlation_analysis(self, columns: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Perform correlation analysis on numeric columns.
        
        Args:
            columns: List of columns to analyze (default: all numeric columns)
            
        Returns:
            Correlation matrix DataFrame
        """
        if self.data is None:
            raise ValueError("No data loaded. Please load data first.")
            
        numeric_data = self.data.select_dtypes(include=[np.number])
        
        if columns:
            numeric_data = numeric_data[columns]
            
        if numeric_data.empty:
            raise ValueError("No numeric columns found for correlation analysis.")
            
        correlation_matrix = numeric_data.corr()
        return correlation_matrix
    
    def create_correlation_heatmap(self, columns: Optional[List[str]] = None, 
                                 figsize: Tuple[int, int] = (10, 8)) -> plt.Figure:
        """
        Create a correlation heatmap.
        
        Args:
            columns: List of columns to include (default: all numeric columns)
            figsize: Figure size tuple
            
        Returns:
            Matplotlib figure object
        """
        correlation_matrix = self.correlation_analysis(columns)
        
        fig, ax = plt.subplots(figsize=figsize)
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                    square=True, linewidths=0.5, ax=ax)
        ax.set_title('Correlation Heatmap')
        plt.tight_layout()
        return fig
    
    def generate_report(self, output_file: str = 'survey_report.html') -> str:
        """
        Generate a comprehensive HTML report of the survey analysis.
        
        Args:
            output_file: Path for the output HTML file
            
        Returns:
            Path to the generated report
        """
        if self.data is None:
            raise ValueError("No data loaded. Please load data first.")
            
        summary = self.get_summary_stats()
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Survey Analysis Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .header {{ color: #2c3e50; border-bottom: 2px solid #3498db; }}
                .section {{ margin: 20px 0; }}
                .stats-table {{ border-collapse: collapse; width: 100%; }}
                .stats-table th, .stats-table td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                .stats-table th {{ background-color: #f2f2f2; }}
            </style>
        </head>
        <body>
            <h1 class="header">Survey Analysis Report</h1>
            
            <div class="section">
                <h2>Summary Statistics</h2>
                <p><strong>Total Responses:</strong> {summary['total_responses']}</p>
                <p><strong>Total Questions:</strong> {summary['total_questions']}</p>
                <p><strong>Numeric Columns:</strong> {len(summary['numeric_columns'])}</p>
                <p><strong>Categorical Columns:</strong> {len(summary['categorical_columns'])}</p>
            </div>
            
            <div class="section">
                <h2>Response Completion Rates</h2>
                <table class="stats-table">
                    <tr><th>Question</th><th>Completion Rate (%)</th></tr>
        """
        
        for col, rate in summary['completion_rate'].items():
            html_content += f"<tr><td>{col}</td><td>{rate:.1%}</td></tr>\n"
        
        html_content += """
                </table>
            </div>
        </body>
        </html>
        """
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        print(f"Report generated: {output_file}")
        return output_file

def create_sample_survey_data(num_responses: int = 100) -> pd.DataFrame:
    """
    Create sample survey data for testing and demonstration.
    
    Args:
        num_responses: Number of survey responses to generate
        
    Returns:
        DataFrame with sample survey data
    """
    np.random.seed(42)
    
    # Generate sample data
    data = {
        'age': np.random.randint(18, 80, num_responses),
        'gender': np.random.choice(['Male', 'Female', 'Other'], num_responses, p=[0.45, 0.45, 0.1]),
        'education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], 
                                    num_responses, p=[0.3, 0.4, 0.25, 0.05]),
        'satisfaction': np.random.randint(1, 6, num_responses),  # 1-5 scale
        'recommend': np.random.choice(['Yes', 'No', 'Maybe'], num_responses, p=[0.6, 0.2, 0.2]),
        'income': np.random.normal(50000, 20000, num_responses).astype(int),
        'experience_rating': np.random.uniform(1, 10, num_responses),
        'department': np.random.choice(['Sales', 'Marketing', 'Engineering', 'HR'], num_responses)
    }
    
    # Convert to DataFrame first
    df = pd.DataFrame(data)
    
    # Add some missing values to simulate real-world data
    missing_indices = np.random.choice(num_responses, size=int(num_responses * 0.05), replace=False)
    for i, col in enumerate(['income', 'experience_rating']):
        indices_to_use = missing_indices[i * len(missing_indices)//2:(i+1) * len(missing_indices)//2]
        df.loc[indices_to_use, col] = np.nan
    
    return df

if __name__ == "__main__":
    # Demonstration of the survey analysis tool
    print("First Class Survey Analysis Tool")
    print("=" * 40)
    
    # Create sample data
    sample_data = create_sample_survey_data(100)
    sample_data.to_csv('sample_survey_data.csv', index=False)
    print("Sample survey data created: sample_survey_data.csv")
    
    # Initialize analyzer and load data
    analyzer = SurveyAnalyzer()
    analyzer.load_data('sample_survey_data.csv')
    
    # Get summary statistics
    summary = analyzer.get_summary_stats()
    print(f"\nSummary: {summary['total_responses']} responses, {summary['total_questions']} questions")
    
    # Analyze specific questions
    satisfaction_analysis = analyzer.analyze_responses('satisfaction')
    print(f"\nSatisfaction Analysis:")
    print(f"Average satisfaction: {satisfaction_analysis.get('mean', 'N/A')}")
    
    # Generate report
    analyzer.generate_report()
    print("\nComprehensive report generated: survey_report.html")