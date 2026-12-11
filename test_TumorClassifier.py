# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: test_TumorClassifier.py
"""
This module contains unit tests for the TumorClassifier class. It uses the pytest 
framework to test the apply_weights method of the TumorClassifier class. These tests 
check for correct score calculation, missing measurements, and invalid weight values 
(values below 0.0 or above 1.0).
"""

# Import required modules and classes
import pytest
from TumorClassifier import TumorClassifier
from TumorWeighter import TumorWeighter

class FakeWeighter:
    """
    This class provides test weights and statistics for the tumor classifier.
    """
    def get_weights(self):
        """
        Returns a dictionary containing equal weights for each of the ten tumor measurements.
        """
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
        Returns the averages and standard deviations for malignant and benign tumors.
        """
        return {
            "malignant_average": {},
            "benign_average": {},
            "malignant_standarddev": {},
            "benign_standarddev": {}
        }


def test_apply_weights_known_score():
    """
    This function tests that the classifier calculates the expected weighted score.
    """
    
    # Initialize the classifier with the FakeWeighter
    classifier = TumorClassifier(FakeWeighter())

    # Define the ten tumor measurement categories
    categories = [
        "Radius", "Texture", "Perimeter", "Area", "Smoothness", 
        "Compactness", "Concavity", "Concave Points", "Symmetry", 
        "Fractal Dimension"
    ]

    # Creates dictionaries with the test averages, standard deviations, and tumor measurements
    averages = {category: 0 for category in categories}
    standarddevs = {category: 2 for category in categories}
    tumor_data = {category: 0 for category in categories}

    # Set the radius to two standard deviations above the average
    tumor_data["Radius"] = 2

    # Calculate the weighted score
    score = classifier.apply_weights(
        tumor_data, averages, standarddevs
    ) 

    # Check that the calculated score matches the expected result
    assert score == pytest.approx(0.1)


def test_apply_weights_missing_measurement():
    """
    This function tests that the classifier raises a ValueError when a required tumor 
    measurement is missing.
    """
    
    # Initialize the classifier with the FakeWeighter
    classifier = TumorClassifier(FakeWeighter())

    # Define the ten tumor measurement categories
    categories = [
        "Radius", "Texture", "Perimeter", "Area", "Smoothness", 
        "Compactness", "Concavity", "Concave Points", "Symmetry", 
        "Fractal Dimension"
    ]

    # Creates dictionaries with the test averages, standard deviations, and tumor measurements
    averages = {category: 0 for category in categories}
    standarddevs = {category: 2 for category in categories}
    tumor_data = {category: 0 for category in categories}

    # Remove one required measurement
    del tumor_data["Radius"]

    # Check that a ValueError is raised when a measurement is missing
    with pytest.raises(ValueError):
        classifier.apply_weights(
            tumor_data, averages, standarddevs
        )


def test_invalid_weight():
    """
    This function tests that the TumorWeighter raises a ValueError when an invalid weight value is provided.
    """

    # Initialize the tumor weighter
    weighter = TumorWeighter("wdbc.data") 

    # Check that weights below 0.0 and above 1.0 raise a ValueError
    with pytest.raises(ValueError):
        weighter.validate_weight(-0.75)
    with pytest.raises(ValueError):
        weighter.validate_weight(1.2)
