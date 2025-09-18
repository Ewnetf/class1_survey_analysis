"""
Example usage of the First Class Survey Analysis Tool

This script demonstrates the key features of the survey analysis framework.
"""

import pandas as pd
import matplotlib.pyplot as plt
from survey_analysis import SurveyAnalyzer, create_sample_survey_data

def main():
    """
    Demonstrate the survey analysis capabilities.
    """
    print("🔍 First Class Survey Analysis - Example Usage")
    print("=" * 50)
    
    # 1. Create and load sample data
    print("\n1. Creating sample survey data...")
    sample_data = create_sample_survey_data(200)
    sample_data.to_csv('example_survey.csv', index=False)
    print(f"✅ Created sample data with {len(sample_data)} responses")
    
    # 2. Initialize analyzer and load data
    print("\n2. Loading data into analyzer...")
    analyzer = SurveyAnalyzer()
    data = analyzer.load_data('example_survey.csv')
    print(f"✅ Data loaded: {data.shape}")
    
    # 3. Get comprehensive summary
    print("\n3. Generating summary statistics...")
    summary = analyzer.get_summary_stats()
    print(f"📊 Total responses: {summary['total_responses']}")
    print(f"📊 Total questions: {summary['total_questions']}")
    print(f"📊 Numeric columns: {len(summary['numeric_columns'])}")
    print(f"📊 Categorical columns: {len(summary['categorical_columns'])}")
    
    # 4. Analyze individual questions
    print("\n4. Analyzing individual survey questions...")
    
    # Analyze satisfaction (numeric)
    satisfaction_results = analyzer.analyze_responses('satisfaction', 'numeric')
    print(f"📈 Satisfaction - Mean: {satisfaction_results['mean']:.2f}, "
          f"Std: {satisfaction_results['std_dev']:.2f}")
    
    # Analyze education (categorical)
    education_results = analyzer.analyze_responses('education', 'categorical')
    print(f"📈 Education - Most common: {education_results['mode']}")
    print(f"📈 Education distribution: {education_results['percentages']}")
    
    # 5. Create visualizations
    print("\n5. Creating visualizations...")
    
    # Bar chart for education
    fig1 = analyzer.create_visualization('education', 'bar')
    plt.savefig('education_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("📊 Education distribution chart saved: education_distribution.png")
    
    # Histogram for age
    fig2 = analyzer.create_visualization('age', 'histogram')
    plt.savefig('age_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("📊 Age distribution chart saved: age_distribution.png")
    
    # Pie chart for recommendations
    fig3 = analyzer.create_visualization('recommend', 'pie')
    plt.savefig('recommendation_pie.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("📊 Recommendation pie chart saved: recommendation_pie.png")
    
    # 6. Correlation analysis
    print("\n6. Performing correlation analysis...")
    correlation_matrix = analyzer.correlation_analysis()
    print("📈 Correlation matrix created for numeric variables")
    
    # Create correlation heatmap
    fig4 = analyzer.create_correlation_heatmap()
    plt.savefig('correlation_heatmap.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("📊 Correlation heatmap saved: correlation_heatmap.png")
    
    # 7. Generate comprehensive report
    print("\n7. Generating comprehensive HTML report...")
    report_path = analyzer.generate_report('comprehensive_survey_report.html')
    print(f"📄 Report generated: {report_path}")
    
    # 8. Additional analysis examples
    print("\n8. Additional analysis examples...")
    
    # Response rates by question
    print("Response rates by question:")
    for col, rate in summary['completion_rate'].items():
        print(f"  {col}: {rate:.1%}")
    
    # Top correlations
    if len(correlation_matrix) > 1:
        # Get upper triangle of correlation matrix
        upper_tri = correlation_matrix.where(
            np.triu(np.ones(correlation_matrix.shape), k=1).astype(bool)
        )
        
        # Find highest correlations
        correlations = upper_tri.stack().sort_values(ascending=False)
        print(f"\nTop 3 correlations:")
        for i, (vars, corr) in enumerate(correlations.head(3).items()):
            print(f"  {i+1}. {vars[0]} & {vars[1]}: {corr:.3f}")
    
    print("\n🎉 Analysis complete! Check the generated files:")
    print("   • comprehensive_survey_report.html")
    print("   • education_distribution.png")
    print("   • age_distribution.png")
    print("   • recommendation_pie.png")
    print("   • correlation_heatmap.png")

if __name__ == "__main__":
    import numpy as np
    main()