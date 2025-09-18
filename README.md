# First Class Survey Analysis

A comprehensive Python framework for analyzing survey data with statistical analysis, visualization, and reporting capabilities.

## Features

🔍 **Data Loading & Processing**
- Support for CSV, Excel, and JSON formats
- Automatic data type detection
- Missing value analysis
- Data quality assessment

📊 **Statistical Analysis**
- Descriptive statistics for all variable types
- Response rate calculations
- Correlation analysis
- Distribution analysis

📈 **Visualizations**
- Bar charts for categorical data
- Histograms for numeric distributions
- Pie charts for proportional data
- Correlation heatmaps
- Box plots for outlier detection

📄 **Reporting**
- Automated HTML report generation
- Summary statistics
- Response completion rates
- Visual charts integration

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Basic Usage

```python
from survey_analysis import SurveyAnalyzer

# Initialize analyzer
analyzer = SurveyAnalyzer()

# Load your survey data
analyzer.load_data('your_survey_data.csv')

# Get summary statistics
summary = analyzer.get_summary_stats()
print(f"Total responses: {summary['total_responses']}")

# Analyze specific questions
results = analyzer.analyze_responses('satisfaction_rating')
print(f"Average satisfaction: {results['mean']}")

# Create visualizations
fig = analyzer.create_visualization('education_level', 'bar')

# Generate correlation analysis
correlation_matrix = analyzer.correlation_analysis()

# Create comprehensive report
analyzer.generate_report('survey_report.html')
```

### Example with Sample Data

```python
from survey_analysis import create_sample_survey_data, SurveyAnalyzer

# Create sample data for testing
sample_data = create_sample_survey_data(100)
sample_data.to_csv('sample_survey.csv', index=False)

# Analyze the sample data
analyzer = SurveyAnalyzer()
analyzer.load_data('sample_survey.csv')
analyzer.generate_report()
```

## Sample Analysis

Run the example script to see the framework in action:

```bash
python example_usage.py
```

This will create:
- Sample survey data with 200 responses
- Multiple visualization charts
- A comprehensive HTML analysis report
- Statistical summaries and correlations

## Data Format

The framework expects survey data in tabular format with:
- Each row representing one survey response
- Each column representing one survey question
- Column names as question identifiers
- Mixed data types (numeric, categorical, text)

Example data structure:
```
age,gender,satisfaction,recommend,income
25,Female,4,Yes,45000
32,Male,5,Yes,52000
28,Other,3,Maybe,48000
```

## API Reference

### SurveyAnalyzer Class

#### Methods

- `load_data(file_path, **kwargs)` - Load survey data from file
- `get_summary_stats()` - Generate comprehensive summary statistics
- `analyze_responses(column, response_type)` - Analyze specific survey question
- `create_visualization(column, chart_type)` - Create charts and graphs
- `correlation_analysis(columns)` - Perform correlation analysis
- `create_correlation_heatmap()` - Generate correlation heatmap
- `generate_report(output_file)` - Create HTML analysis report

#### Supported Chart Types

- `'bar'` - Bar charts for categorical data
- `'pie'` - Pie charts for proportional data
- `'histogram'` - Histograms for numeric distributions
- `'box'` - Box plots for outlier analysis
- `'auto'` - Automatic chart type selection

## Requirements

- Python 3.7+
- pandas >= 1.5.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- seaborn >= 0.11.0
- scipy >= 1.9.0
- openpyxl >= 3.0.0

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.