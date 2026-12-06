import os
import math
#This is an import file, we're essentially just importing and separating the data
filename = "wdbc.data"

import pandas as pd
def generate_data(filename):
    # Check if dataset exists
    if not os.path.isfile(filename):
        raise FileNotFoundError("Dataset file not found.")
        
    data = {}
    with open(filename, 'r') as file:
        for line in file:
            if not line.strip():
                continue
            #the following data contains the mean for each tumor
            values = line.strip().split(",")
            if len(values) != 32:
                raise ValueError("Incorrect number of values in data.")
            if "" in values:
                raise ValueError("Missing value in data.")

            if values[1] not in ("M", "B"):
                raise ValueError("Missing diagnosis."
                                 )
            id = int(values[0])
            #note that this only returns the mean data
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
                if category != "Diagnosis":
                    if not math.isfinite(value):
                        raise ValueError(f"Invalid measurement for {category}.")
            yield id, tumor_data

def import_data(filename):
    """
    Imports the data into a dictonary.
    """
    data = {}
    for id, tumor_data in generate_data(filename):
        data[id] = tumor_data # using the generator to get the tumor data one at a time

    # List comprehension
    radii = [tumor["Radius"] for tumor in data.values()]
    
    return data
