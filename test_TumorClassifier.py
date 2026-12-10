# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: test_TumorClassifier.py
"""
This module contains unit tests for the TumorClassifier class. It uses the pytest framework to test the apply_weights method of the TumorClassifier class. 
These tests check for correct score calculation, missing measurements, and invalid weight values (values below 0.0 or above 1.0).
"""
import pytest
from TumorClassifier import TumorClassifier
from TumorWeighter import TumorWeighter

class FakeWeighter:
    """
    This method provides test weights and statistics for the tumor classifier.
    """
    def get_weights(self):
        return {
            "Radius": 0.1,
            "Texture": 0.1,
            "Perimeter": 0.1,
            "Area": 0.1,
            "Smoothness": 0.1,
            "Compactness": 0.1,
            "Concavity": 0.1,
            "Concave Points": 0.1,
            "Symmetry": 0.1,
            "Fractal Dimension": 0.1
        }
        
    def get_stats(self):
        """
        This method returns a dictionary containing the average and standard deviation for both malignant and benign tumors.
        """
        return {
            "malignant_average": {},
            "benign_average": {},
            "malignant_standarddev": {},
            "benign_standarddev": {}
        }

def test_apply_weights_known_score():
    """
    This method tests that the classifier calculates the expected weighted score.
    """
    classifier = TumorClassifier(FakeWeighter()) # This line creates an instance of the TumorClassifier class, with the FakeWeighter class as an argument. 
    # This allows us to use the provided test weights and statistics for the tumor classifier from The FakeWeighter class.

    categories = [
        "Radius", "Texture", "Perimeter", "Area", "Smoothness", 
        "Compactness", "Concavity", "Concave Points", "Symmetry", 
        "Fractal Dimension"
    ]

    averages = {category: 0 for category in categories} # This line creates a dictionary, where each category is initialized to 0.
    standarddevs = {category: 2 for category in categories} # This line creates a dictionary, where each category is initialized to 2.
    tumor_data = {category: 0 for category in categories} # This line creates a dictionary, where each category is initialized to 0. This represents the actual tumor measurement values.

    # Radius is 2 standard deviations above the average
    tumor_data["Radius"] = 2

    score = classifier.apply_weights(
        tumor_data, averages, standarddevs
    ) 

    assert score == pytest.approx(0.1) # This line asserts that the calculated score is approximately equal to 0.1 (the expected weighted score based on the provided tumor data and weights).

def test_apply_weights_missing_measurement():
    """
    This method tests that the classifier raises a ValueError when a required tumor measurement is missing.
    """
    classifier = TumorClassifier(FakeWeighter())

    categories = [
        "Radius", "Texture", "Perimeter", "Area", "Smoothness", 
        "Compactness", "Concavity", "Concave Points", "Symmetry", 
        "Fractal Dimension"
    ]

    averages = {category: 0 for category in categories}
    standarddevs = {category: 2 for category in categories}
    tumor_data = {category: 0 for category in categories}

    # Remove one required measurement
    del tumor_data["Radius"]

    with pytest.raises(ValueError):
        classifier.apply_weights(
            tumor_data, averages, standarddevs
        ) # This line asserts that a ValueError is raised when the apply_weights method is called with tumor_data that is missing a required measurement (in this case, "Radius").

def test_invalid_weight():
    """
    This method tests that the TumorWeighter raises a ValueError when an invalid weight value is provided.
    """
    weighter = TumorWeighter("wdbc.data") 

    with pytest.raises(ValueError):
        weighter.validate_weight(-0.75) # These lines assert that a ValueError is raised when the validate_weight method is called with an invalid weight value (below 0.0).
    with pytest.raises(ValueError):
        weighter.validate_weight(1.2) # These lines assert that a ValueError is raised when the validate_weight method is called with an invalid weight value (over 1.0).
