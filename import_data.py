# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: import_data.py

"""
This module imports the data from the wdbc.data file and separates it into a dictionary format.
It includes error handling to ensure that the data is correctly formatted and complete. 
This module also includes a generator function, generate_data, to read in the data line by line and yield each tumor's information as a dictionary;
utilizing a list comprehension to obtain the radii of all tumors for further analysis.
"""

import os
import math
# This is an import file, we're essentially just importing and separating the data
filename = "wdbc.data"

import pandas as pd
def generate_data(filename):
    """
    This method generates the data from the wdbc.data file and yields each tumor's information as a dictionary.
    """
    # Check if dataset exists
    if not os.path.isfile(filename): # This line raises a FileNotFoundError if the dataset file does not exist in the current directory.
        raise FileNotFoundError("Dataset file not found.")
        
    data = {}
    with open(filename, 'r') as file: # With open, opens the file and then automaticallyn closes it once all of the data is read in.
        for line in file:
            if not line.strip():
                continue
            # The following data contains the mean for each tumor
            values = line.strip().split(",")
            if len(values) != 32:
                raise ValueError("Incorrect number of values in data.")
            if "" in values:
                raise ValueError("Missing value in data.")

            if values[1] not in ("M", "B"):
                raise ValueError("Missing diagnosis."
                                 )
            id = int(values[0])
            # Note that this only returns the mean data
            #all of our calculations will these values only
            tumor_data = {
                "Diagnosis": values[1],
                "Radius": float(values[2]),
                "Texture": float(values[3]),
                "Perimeter": float(values[4]),
                "Area": float(values[5]),
                "Smoothness": float(values[6]),
                "Compactness": float(values[7]),
                "Concavity": float(values[8]),
                "Concave Points": float(values[9]),
                "Symmetry": float(values[10]),
                "Fractal Dimension": float(values[11])
            }
            for category, value in tumor_data.items():
                if category != "Diagnosis": # This line checks if the category is not "Diagnosis" before checking if the value is finite. 
                    if not math.isfinite(value): # This line raises a ValueError if the value is not finite (i.e., it is NaN or infinite), ensuring that all values are finite numbers.
                        raise ValueError(f"Invalid value for {category}: {value}")


def import_data(filename):
    """
    This method imports the data into a dictionary.
    """
    data = {}
    for id, tumor_data in generate_data(filename):
        data[id] = tumor_data # This line uses the generator to get the tumor data one at a time.

    # List comprehension
    radii = [tumor["Radius"] for tumor in data.values()]
    
    return data
    
