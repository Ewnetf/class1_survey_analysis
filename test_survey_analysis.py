"""
Test suite for the First Class Survey Analysis Tool

Simple tests to validate core functionality.
"""

import unittest
import pandas as pd
import numpy as np
import tempfile
import os
from survey_analysis import SurveyAnalyzer, create_sample_survey_data

class TestSurveyAnalyzer(unittest.TestCase):
    """Test cases for SurveyAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.analyzer = SurveyAnalyzer()
        self.sample_data = create_sample_survey_data(50)
        
        # Create temporary CSV file
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False)
        self.sample_data.to_csv(self.temp_file.name, index=False)
        self.temp_file.close()
    
    def tearDown(self):
        """Clean up test fixtures."""
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
    
    def test_load_data(self):
        """Test data loading functionality."""
        data = self.analyzer.load_data(self.temp_file.name)
        
        self.assertIsInstance(data, pd.DataFrame)
        self.assertEqual(len(data), 50)
        self.assertGreater(len(data.columns), 0)
        self.assertIsNotNone(self.analyzer.data)
    
    def test_get_summary_stats(self):
        """Test summary statistics generation."""
        self.analyzer.load_data(self.temp_file.name)
        summary = self.analyzer.get_summary_stats()
        
        self.assertIsInstance(summary, dict)
        self.assertIn('total_responses', summary)
        self.assertIn('total_questions', summary)
        self.assertIn('missing_values', summary)
        self.assertIn('completion_rate', summary)
        self.assertEqual(summary['total_responses'], 50)
    
    def test_analyze_responses_numeric(self):
        """Test numeric response analysis."""
        self.analyzer.load_data(self.temp_file.name)
        results = self.analyzer.analyze_responses('age', 'numeric')
        
        self.assertIsInstance(results, dict)
        self.assertIn('mean', results)
        self.assertIn('median', results)
        self.assertIn('std_dev', results)
        self.assertIn('quartiles', results)
        self.assertEqual(results['response_type'], 'numeric')
    
    def test_analyze_responses_categorical(self):
        """Test categorical response analysis."""
        self.analyzer.load_data(self.temp_file.name)
        results = self.analyzer.analyze_responses('gender', 'categorical')
        
        self.assertIsInstance(results, dict)
        self.assertIn('frequency_distribution', results)
        self.assertIn('percentages', results)
        self.assertIn('mode', results)
        self.assertEqual(results['response_type'], 'categorical')
    
    def test_correlation_analysis(self):
        """Test correlation analysis."""
        self.analyzer.load_data(self.temp_file.name)
        correlation_matrix = self.analyzer.correlation_analysis()
        
        self.assertIsInstance(correlation_matrix, pd.DataFrame)
        self.assertGreater(len(correlation_matrix), 0)
        # Check if matrix is square
        self.assertEqual(correlation_matrix.shape[0], correlation_matrix.shape[1])
    
    def test_create_visualization(self):
        """Test visualization creation."""
        self.analyzer.load_data(self.temp_file.name)
        
        # Test bar chart
        fig = self.analyzer.create_visualization('gender', 'bar')
        self.assertIsNotNone(fig)
        
        # Test histogram
        fig = self.analyzer.create_visualization('age', 'histogram')
        self.assertIsNotNone(fig)
    
    def test_generate_report(self):
        """Test HTML report generation."""
        self.analyzer.load_data(self.temp_file.name)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as temp_report:
            report_path = self.analyzer.generate_report(temp_report.name)
            
            self.assertTrue(os.path.exists(report_path))
            self.assertTrue(report_path.endswith('.html'))
            
            # Check if file has content
            with open(report_path, 'r') as f:
                content = f.read()
                self.assertIn('<html>', content)
                self.assertIn('Survey Analysis Report', content)
            
            os.unlink(report_path)

class TestSampleDataGeneration(unittest.TestCase):
    """Test cases for sample data generation."""
    
    def test_create_sample_survey_data(self):
        """Test sample data creation."""
        data = create_sample_survey_data(100)
        
        self.assertIsInstance(data, pd.DataFrame)
        self.assertEqual(len(data), 100)
        self.assertGreater(len(data.columns), 0)
        
        # Check for expected columns
        expected_columns = ['age', 'gender', 'education', 'satisfaction', 'recommend']
        for col in expected_columns:
            self.assertIn(col, data.columns)
        
        # Check data types
        self.assertTrue(pd.api.types.is_numeric_dtype(data['age']))
        self.assertTrue(pd.api.types.is_object_dtype(data['gender']))

class TestErrorHandling(unittest.TestCase):
    """Test error handling and edge cases."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.analyzer = SurveyAnalyzer()
    
    def test_analyze_without_data(self):
        """Test analysis methods without loaded data."""
        with self.assertRaises(ValueError):
            self.analyzer.get_summary_stats()
        
        with self.assertRaises(ValueError):
            self.analyzer.analyze_responses('age')
        
        with self.assertRaises(ValueError):
            self.analyzer.create_visualization('age')
    
    def test_invalid_column(self):
        """Test analysis with invalid column name."""
        data = create_sample_survey_data(10)
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as temp_file:
            data.to_csv(temp_file.name, index=False)
            
            self.analyzer.load_data(temp_file.name)
            
            with self.assertRaises(ValueError):
                self.analyzer.analyze_responses('nonexistent_column')
            
            with self.assertRaises(ValueError):
                self.analyzer.create_visualization('nonexistent_column')
            
            os.unlink(temp_file.name)

def run_tests():
    """Run all tests and return results."""
    print("Running First Class Survey Analysis Tests")
    print("=" * 45)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestSurveyAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestSampleDataGeneration))
    suite.addTests(loader.loadTestsFromTestCase(TestErrorHandling))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print(f"\nTests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("✅ All tests passed!")
        return True
    else:
        print("❌ Some tests failed!")
        return False

if __name__ == "__main__":
    run_tests()