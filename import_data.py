# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: import_data.py

"""
This module imports the data from the wdbc.data file and separates it into a dictionary.
It includes error handling to ensure that the data is correctly formatted and complete. 
This module also includes a generator function, generate_data, which reads the data 
line by line and yield each tumor's information as a dictionary. A list comprehension 
is used to obtain the radii of all tumors for further analysis.
"""

# Import required modules
import os
import math

filename = "wdbc.data"

import pandas as pd
def generate_data(filename):
    """
    This generator function generates the data from the wdbc.data file and yields 
    each tumor's information as a dictionary.
    """
    
    # Check that the dataset file exists
    if not os.path.isfile(filename):
        raise FileNotFoundError("Dataset file not found.")
        
    data = {}

    # Open and read the dataset
    with open(filename, 'r') as file:
        for line in file:
            
            # Skip empty lines
            if not line.strip():
                continue
                
            # Separate the values from each line
            values = line.strip().split(",")
            
            # Validate the number of values and check for missing data
            if len(values) != 32:
                raise ValueError("Incorrect number of values in data.")
                
            if "" in values:
                raise ValueError("Missing value in data.")

            # Validate the tumor diagnosis
            if values[1] not in ("M", "B"):
                raise ValueError("Missing diagnosis."
                                 )
            id = int(values[0])
            
            # Extract the mean measurements from each tumor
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

            # Check that all tumor measurements are finite numbers.
            for category, value in tumor_data.items():
                if category != "Diagnosis":
                    if not math.isfinite(value):
                        raise ValueError(f"Invalid value for {category}: {value}")

            # Yield the tumor ID and its measurements
            yield id, tumor_data


def import_data(filename):
    """
    Imports tumor data into a dictionary using the generate_data generator function.
    """
    
    # Store each tumor's information using its ID as the dictionary key
    data = {}
    for id, tumor_data in generate_data(filename):
        data[id] = tumor_data

    # Use a list comprehension to extract the radii of all tumors
    radii = [tumor["Radius"] for tumor in data.values()]
    
    return data
    
