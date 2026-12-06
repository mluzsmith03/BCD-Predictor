import pytest
from TumorClassifier import TumorClassifier
from TumorWeighter import TumorWeighter

class FakeWeighter:
    """
    Provides test weights and statistics for the tumor classifier.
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
        return {
            "malignant_average": {},
            "benign_average": {},
            "malignant_standarddev": {},
            "benign_standarddev": {}
        }

def test_apply_weights_known_score():
    """
    Test that the classifier calculates the expected weighted score.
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

    # Radius is 2 standard deviations above the average
    tumor_data["Radius"] = 2

    score = classifier.apply_weights(
        tumor_data, averages, standarddevs
    )

    assert score == pytest.approx(0.1)

def test_apply_weights_missing_measurement():
    """
    Test that a missing tumor measurement raises a ValueError.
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
        )

def test_invalid_weight():
    weighter = TumorWeighter("wdbc.data")

    with pytest.raises(ValueError):
        weighter.validate_weight(-0.75)
    with pytest.raises(ValueError):
        weighter.validate_weight(1.2)