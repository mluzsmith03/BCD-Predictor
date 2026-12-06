import math
from import_data import import_data

class TumorWeighter:
    """
    In this class, we are allowing the user to define weights for each property.
    """
    def __init__(self, filename):
        self.__data = import_data(filename) #all of them will be private so they can't be modified
        self.__weights = {}
        self.__malignant_average = {}
        self.__benign_average = {}
        self.__malignant_standarddev = {}
        self.__benign_standarddev = {}
        #get a copy instead in TumorClassifer
        self.normalize_data()

    def validate_weight(self, weight):
        if not math.isfinite(weight):
            raise ValueError("Weight has to be a finite number.")

        if weight < 0 or weight > 1:
            raise ValueError("Weight must be between 0 and 1.")

    def get_weights(self):
        categories = [
            "Radius", "Texture", "Perimeter", "Area", "Smoothness", "Compactness", "Concavity", "Concave Points",
            "Symmetry", "Fractal Dimension"
        ]

        while True:
            self.__weights = {}
            total_weight = 0 #starting value for summing the weights

            try:
                for category in categories:
                    weight = float(input(f"Enter weight for {category}: "))

                    self.validate_weight(weight)
                    self.__weights[category] = weight
                    total_weight += weight 

            except ValueError as error:
                print(f"Invalid input: {error}")
                print("Please enter all weights again")
                continue

            if abs(total_weight - 1.0) > 1e-6:
                print("The weights must add up to 1. Please try again.")
                continue

            print("Your weights:", self.__weights)
            choice = input("Are these correct? (Y/N): ").strip().upper()

            if choice == "Y":
                return self.__weights.copy()

            print("Please enter your weights again.")

    def normalize_data(self):
        #we're going to calculate the mean for the malignant and benign values separately
        #first we need to find the malignant values in import_data
        self.malignant_data = {}
        self.benign_data = {}
        self.__malignant_average = {} #these are the averages for each category, ids not necessary
        self.__benign_average = {}

        self.__malignant_standarddev = {}
        self.__benign_standarddev = {}

        for tumor_id, properties in self.__data.items():
            if properties["Diagnosis"] == "M":
                self.malignant_data[tumor_id] = properties
            else:
                self.benign_data[tumor_id] = properties

        num_malignant = len(self.malignant_data)
        num_benign = len(self.benign_data)

        categories = [
            "Radius", "Texture", "Perimeter", "Area", "Smoothness", "Compactness", "Concavity", "Concave Points",
            "Symmetry", "Fractal Dimension"
            ]

        #the following gives us the average malignant and benign values so we can compare the data to it
        for category in categories:
            self.__malignant_average[category] = sum(properties[category] for properties in self.malignant_data.values())/num_malignant
            self.__benign_average[category] = sum(properties[category] for properties in self.benign_data.values())/num_benign

        for category in categories:
            self.__malignant_standarddev[category] = (sum((properties[category] - self.__malignant_average[category])**2
                                                        for properties in self.malignant_data.values())/num_malignant)**0.5
            self.__benign_standarddev[category] = (sum((properties[category] - self.__benign_average[category])**2
                                                     for properties in self.benign_data.values())/num_benign)**0.5

        return self.__malignant_average, self.__benign_average, self.__malignant_standarddev, self.__benign_standarddev

    def get_stats(self): #this is for the class TumorWeighter to have access to copies of the data
        return {"malignant_average": self.__malignant_average.copy(), "benign_average": self.__benign_average.copy(), 
                "malignant_standarddev": self.__malignant_standarddev.copy(), "benign_standarddev": self.__benign_standarddev.copy()
               }
