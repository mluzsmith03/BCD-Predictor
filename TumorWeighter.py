# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: TumorWeighter.py

"""
This module allows users to assign weights to tumor properties and calculates
the averages and standard deviations for benign and malignant tumors.
"""

import math
from import_data import import_data

class TumorWeighter:
    """
    In this class, we are allowing the user to define weights for each property.
    """
    def __init__(self, filename):
        """
        Initializes tumor data, weights, and statistics.
        """
        # Import tumor data and initialize private dictionaries
        self.__data = import_data(filename)
        self.__weights = {}
        self.__malignant_average = {}
        self.__benign_average = {}
        self.__malignant_standarddev = {}
        self.__benign_standarddev = {}
        
        # Calculate tumor averages and standard deviations
        self.normalize_data()
        

    def validate_weight(self, weight):
        """
        Checks that a weight is finite and between 0 and 1.
        """
        # Ensure the weight is a valid number
        if not math.isfinite(weight):
            raise ValueError("Weight has to be a finite number.")

        # Ensure the weight is within the allowed range
        if weight < 0 or weight > 1:
            raise ValueError("Weight must be between 0 and 1.")

    
    def get_weights(self):
        """
        Collects and validates user-defined weights.
        """
        categories = [
            "Radius", "Texture", "Perimeter", "Area", "Smoothness",
            "Compactness", "Concavity", "Concave Points", "Symmetry",
            "Fractal Dimension"
        ]

        while True:
            self.__weights = {}
            total_weight = 0

            try:
                # Collect and validate a weight for each tumor property
                for category in categories:
                    weight = float(input(f"Enter weight for {category}: "))

                    self.validate_weight(weight)
                    self.__weights[category] = weight
                    total_weight += weight 

            except ValueError as error:
                print(f"Invalid input: {error}")
                print("Please enter all weights again")
                continue

            # Make sure all weights add up to 1
            if abs(total_weight - 1.0) > 1e-6:
                print("The weights must add up to 1. Please try again.")
                continue

            # Ask the user to confirm their selected weights
            print("Your weights:", self.__weights)
            choice = input("Are these correct? (Y/N): ").strip().upper()

            if choice == "Y":
                return self.__weights.copy()

            print("Please enter your weights again.")

    
    def normalize_data(self):
        """
        Separates tumor data and calculates averages and standard deviations.
        """
        self.malignant_data = {}
        self.benign_data = {}
        
        self.__malignant_average = {}
        self.__benign_average = {}
        self.__malignant_standarddev = {}
        self.__benign_standarddev = {}

        # Separate tumors by diagnosis
        for tumor_id, properties in self.__data.items():
            if properties["Diagnosis"] == "M":
                self.malignant_data[tumor_id] = properties
            else:
                self.benign_data[tumor_id] = properties

        num_malignant = len(self.malignant_data)
        num_benign = len(self.benign_data)

        categories = [
            "Radius", "Texture", "Perimeter", "Area", "Smoothness", 
            "Compactness", "Concavity", "Concave Points", "Symmetry", 
            "Fractal Dimension"
        ]

        # Calculates average measurements for each diagnosis
        for category in categories:
            self.__malignant_average[category] = (
                sum(properties[category] for properties in self.malignant_data.values()) / num_malignant
            )
            
            self.__benign_average[category] = (
                sum(properties[category] for properties in self.benign_data.values()) / num_benign
            )

        # Calculate standard deviations for each diagnosis
        for category in categories:
            self.__malignant_standarddev[category] = (
                sum((properties[category] - self.__malignant_average[category])**2
                    for properties in self.malignant_data.values()) / num_malignant
            )**0.5
            
            self.__benign_standarddev[category] = (
                sum((properties[category] - self.__benign_average[category])**2
                    for properties in self.benign_data.values())/num_benign
            )**0.5

        return (
            self.__malignant_average,
            self.__benign_average,
            self.__malignant_standarddev,
            self.__benign_standarddev
        )

    
    def get_stats(self):
        """
        Returns copies of of the calculated tumor statistics.
        """
        return {"malignant_average": self.__malignant_average.copy(), 
                "benign_average": self.__benign_average.copy(), 
                "malignant_standarddev": self.__malignant_standarddev.copy(), 
                "benign_standarddev": self.__benign_standarddev.copy()
        }
