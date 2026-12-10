# Authors: Sakara Hylton El, Samantha Mieczkowski, and Miranda Smith
# Date: December 10th, 2026
# File name: testing_generator.py

"""
This script is used to test the import_data.py module to make sure it works properly. It generates the data from the wdbc.data file and then import it using the import_data function.
"""
from import_data import generate_data, import_data

if __name__ == "__main__":
    # Test the generator to make sure it works correctly.
    print("Testing generator...")

    generator = generate_data("wdbc.data")

    first_tumor = next(generator)
    # Test the import function to make sure it works correctly.
    print("\nTesting import_data...")

    print("First tumor:", first_tumor)


    data = import_data("wdbc.data")
    # Looping through all of the data and printing it out to make sure it was imported correctly.
    for tumor_id, tumor_data in data.items():
        print(f"Tumor ID: {tumor_id}, Data: {tumor_data}")


    # Check that the data was imported correctly
    if len(data) == 569:
        print("\nThe dataset was imported successfully!\n")

    else:
        print("\nError something may be wrong with the dataset/Incorrect dataset.\n")
