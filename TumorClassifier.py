# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: TumorClassifier.py

"""
This module classifies tumors as benign or malignant using weighted measurements. 
It uses tumor characteristics to calculate a classification based on their assigned
weights.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class TumorClassifier:
    """
    This class processes the calculations and data acquired from TumorWeighter and actually applies the weights.
    It also plots the weights.
    """
    def __init__(self, weighter):
        """
        Initializes the classifier with tumor weights and statistics.
        """
        # Store the tumor weighter object
        self.weighter = weighter

        # Retrieve the weights assigned to each tumor property
        self.weights = weighter.get_weights()

        # Retrieve the averages and standard deviation
        stats = weighter.get_stats()
        
        self.malignant_average = stats["malignant_average"]
        self.benign_average = stats["benign_average"]
        
        self.malignant_std = stats["malignant_standarddev"]
        self.benign_std = stats["benign_standarddev"]

    
    def __str__(self):
        """
        Returns the assigned tumor weights as a formatted string.
        """
        weight_strings = [
            f"{category}: {weight:.1%}"
            for category, weight in self.weights.items()
        ]

        return "Tumor Classifier Weights:\n" + "\n".join(weight_strings)

    
    def __eq__(self, other):
        """
        Compares two classifiers based on their assigned weights.
        """
        if not isinstance(other, TumorClassifier):
            return NotImplemented

        return self.weights == other.weights

    
    def apply_weights(self, tumor_data, averages, standarddevs):
        """
        This method calculates the weighted score of the tumor by using the measurements and their weights.
        """
        
        categories = [
            "Radius", "Texture", "Perimeter", "Area", "Smoothness", "Compactness", "Concavity",
            "Concave Points", "Symmetry", "Fractal Dimension"
        ]

        # Check that all required measurements and statistics are available
        for category in categories:
            if category not in tumor_data:
                raise ValueError(f"Missing tumor measurement: {category}")

            if category not in averages:
                raise ValueError(f"Missing average: {category}")

            if category not in standarddevs:
                raise ValueError(f"Missing standard deviation: {category}")

            if category not in self.weights:
                raise ValueError(f"Missing weight: {category}")

            if standarddevs[category] < 0:
                raise ValueError(f"Standard deviation cannot be negative.")
        
        total_score = 0

        # Collect tumor measurements and weights in category order
        tumor_values = []
        for category in categories:
            tumor_values.append(tumor_data.get(category))

        weight_values = []
        for category in categories:
            weight_values.append(self.weights.get(category))

        # Pair measurements and weights using zip
        for category, value, weight in zip( categories, tumor_values, weight_values):
            std = standarddevs[category]
                
            # Avoid division by zero
            if std != 0:
                difference = (value - averages[category]) / std

                # Apply the user-defined weight
                total_score += weight * (difference ** 2)

        return total_score

    
    def classify_tumor(self, tumor_data):
        """
        Predicts whether an individual tumor is benign or malignant.
        """
        # Calculate the tumor's distance from each diagnosis group
        benign_score = self.apply_weights(
            tumor_data,
            self.benign_average,
            self.benign_std
        )

        malignant_score = self.apply_weights(
            tumor_data,
            self.malignant_average,
            self.malignant_std
        )

        # Assign the dianosis based on the lower score
        if benign_score < malignant_score:
            diagnosis = "B"
        elif malignant_score < benign_score:
            diagnosis = "M"
        else:
            diagnosis = "Undetermined"

        # Calculate the combined classification score
        if benign_score + malignant_score == 0:
            combined_score = 0
        else:
            combined_score = (
                (benign_score - malignant_score)/(benign_score + malignant_score)
            )
        return benign_score, malignant_score, combined_score, diagnosis

    
    def classify_all(self, data):
        """
        Classifies all tumors and returns the results in a DataFrame.
        """
        results = []

        # Classify each tumor and store its results
        for tumor_id, tumor_data in data.items():
            benign_score, malignant_score, combined_score, diagnosis = (
                self.classify_tumor(tumor_data)
            )

            results.append({
                "Tumor ID": tumor_id,
                "Actual Diagnosis": tumor_data["Diagnosis"],
                "Benign Score": benign_score,
                "Malignant Score": malignant_score,
                "Combined Score": combined_score,
                "Predicted Diagnosis": diagnosis
            })
        return pd.DataFrame(results)

    
    def plot_distribution(self, results):
        """
        Creates plots to visualize classification scores and weights.
        """
        benign = results[results["Actual Diagnosis"] == "B"]
        malignant = results[results["Actual Diagnosis"] == "M"]

        # Create a histogram comparing benign and malignant scores
        score_intervals = np.linspace(-1, 1, 21)
        plt.figure(figsize = (10, 6))
        plt.hist(benign["Combined Score"], bins=score_intervals, 
                 color = "blue", alpha = 0.5, label = "Benign")
        plt.hist(malignant["Combined Score"], bins = score_intervals, 
                 color = "red", alpha = 0.5, label = "Malignant")
        plt.axvline(x = 0, color = "black", linestyle = "--")
        plt.xlabel("Combined Classification Score")
        plt.ylabel("Number of Tumors")
        plt.title("Distribution of Classification Scores")
        plt.legend()
        plt.show()

        # Create a scatter plot comparing benign and malignant scores
        plt.figure(figsize = (8,8))
        plt.scatter(benign["Benign Score"], benign["Malignant Score"],
                    color = "blue", alpha = 0.5, label = "Benign")
        plt.scatter(malignant["Benign Score"], malignant["Malignant Score"], 
                    color = "red", alpha = 0.5, label = "Malignant")

        max_score = max(
            results["Benign Score"].max(), 
            results["Malignant Score"].max()
        )
        boundary = np.linspace(0, max_score, 100)

        plt.plot(boundary, boundary, color = "black", 
                 linestyle = "--", label = "Classification Boundary")

        plt.xlabel("Benign Distance Score")
        plt.ylabel("Malignant Distance Score")
        plt.title("Benign vs. Malignant Tumor Scores")
        plt.xlim(0, max_score)
        plt.ylim(0, max_score)
        plt.gca().set_aspect("equal")
        plt.legend()
        plt.show()

        # Create a bar chart displaying the assigned weights
        categories = list(self.weights.keys())
        weight_values = list(self.weights.values())
        
        plt.figure(figsize=(10,6))
        plt.barh(categories, weight_values, color = "steelblue")
        plt.xlabel("Assigned Weight")
        plt.ylabel("Tumor Characteristic")
        plt.title("User-Defined Tumor Characteristic Weights")
        plt.xlim(0, 1)
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.show()
