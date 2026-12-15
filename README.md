# Project Title: Breast Cancer Diagnosis Predictor 
## Project Description
This project addresses the problem of distinguishing between benign and malignant tumors using the Wisconsin Diagnostic Breast Cancer (WDBC) Dataset from the UCI Machine Learning Repository. The dataset, collected in 1995, contains 569 samples and 30 numeric features, each characterized by measurements, including radius, texture, perimeter, area, smoothness, compactness, concavity, concave points, symmetry, and fractal dimension. These each were measured in three ways: mean, standard error, and worst value. Our program will be able to improve the understanding of correct breast cancer diagnosis. Intended users include healthcare providers, researchers, and students interested in biomedical data analysis. The goal of this project is to explore how data analysis can help distinguish between benign and malignant tumors and improve the understanding of a correct breast cancer diagnosis.
## Project Functionalities
- Importing and validating the tumor data from the WDBC dataset.
- Allows users to input weights to ten tumor characteristics.
- Calculates the average measurements and standard deviations for benign and malignant tumors.
- Uses the calculated scores to predict whether the tumor is benign or malignant.
- Utilizes a Pandas DataFrame to display the classification results.
- Plotting the data to visually compare the classification scores and the user-defined weights.
- Exporting all of the classification results into a CSV file.
## Data Source
For this project, we used the Wisconsin Diagnostic Breast Cancer Dataset from the UCI Machine Learning Repository. It contains:
- 569 samples
- 30 original numerical features
- Only used 10 tumor characteristics for this project (obtaining the mean measurements).
- Diagnosis categories:
  - B = Benign
  - M = Malignant
### Data Source Link:
UCI Machine Learning Repository – Wisconsin Diagnostic Breast Cancer Dataset
https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
## Project File/Module Structure
This project is separated into multiple python modules, using a Jupyter Notebook for the main code.
- **main.ipynb**
  
  - This file contains the main function for the tumor classification project. It imports the necessary data, initializes the TumorWeighter and TumorClassifier classes, and runs the classification process.*
- **TumorClassifier.py**
  - This file classifies tumors as benign or malignant using weighted measurements. It uses tumor characteristics to calculate a classification based on their assigned weights.
- **TumorWeighter.py**
  - This file allows users to assign weights to tumor properties and calculates the averages and standard deviations for benign and malignant tumors.
- **import_data.py**
  - This file imports the data from the wdbc.data file and separates it into a dictionary. It includes error handling to ensure that the data is correctly formatted and complete. It also includes a generator function, generate_data, which reads the data line by line and yield each tumor's information as a dictionary. Additionally, a list comprehension is used to obtain the radii of all tumors for further analysis.
- **testing_generator.py**
  - This file tests the import_data.py module to make sure it works properly. It generates the data from the wdbc.data file and then imports it using the import_data function.
- **test_TumorClassifier.py**
  - This file contains unit tests for the TumorClassifier class. It uses the pytest framework to test the apply_weights method of the TumorClassifier class. These tests check for correct score calculation, missing measurements, and invalid weight values (values below 0.0 or above 1.0).
- **wdbc.data**
  - This file includes the WDBC dataset.
- **tumor_results.csv**
  - This file contains the classification results exported by the main program.
## Project Dependencies/environments/libraries
- **Pandas:** Used to organize the data.
- **NumPy:** Used for the numerical calculations.
- **Matplotlib:** Used to visualize the distribution of tumors from malignant to benign on a scaled based on different weights.
- **Pytest:** Used to test the accuracy of the weighted score calculations and raise errors to invalid weights.
- **Built-in os:** Used to verify the file path location
- **Math:** Used to validate numerical values and weights
- **Jupyter Notebook:** Used to run the main program
### Python Version
We used Python 3.14
### Dependencies 
After installing Python 3.14, install these required libraries by opening a terminal or Command Prompt:
python -m pip install pandas numpy matplotlib pytest jupyter ipykernel

Jupyter Notebook Kernel should already have the required libraries installed. If not, register the Python environment as a Jupyter kernel. You can register it by running the following command in the Command Prompt or terminal: 
python -m ipykernel install --user --name=myenv --display-name "Python(myenv)"
## How to Run the Program
### Windows Instructions
- Download the project repository from **GitHub**
- Save all of the files into one folder
- Open the project folder in File Explorer (make sure that the dataset file **wdbc.data** is in the same folder as main.ipynb and the other Python modules).
- Open **Anaconda Navigator** (download Python if you do not already have it installed on your computer).
- Find **Jupyter Notebook** and click **Launch**.
- A browser tab  will open, in it contains your computers folders. Find the folder you just made that contains all of the project files.
- Open the file labeled **main.ipynb**
- Inside of the **main.ipynb** file, make sure that the kernel on the top-right corner say Python 3 (ipykernel). If it does not change it to that by clicking **Kernel (if you hover the mouse over it, it should say switch kernel) > Select Kernel > Python 3(ipykernel)**.
- Run the cells from top to bottom.
- When asked to input the weights make sure it is a decimal number between 0.0 and 1.0 for each of the 10 tumor characteristics.
  *Make sure all of the 10 weights add up to 1.0*
- Next confirm the weights by typing **Y** and press enter when asked to confirm.
- View and check the results: The calculated tumor scores, classification results and charts will appear in the notebook.

  *A new file named tumor_results.csv will be automatically save to your project folder*
## Project Requirements
### How the Project Meets Part 1 Requirements
| Requirement | Implementation | 
| --- | --- |
|Classes |TumorWeighter and TumorClassifier. These two classes are connected through composition. The TumorWeighter class allows users to select tumor characteristics and adjust their weights (i.e. how important a user deems the attribute) in the analysis. The TumorClassifier class will use those weighted characteristics to calculate a numerical score for each tumor.|
|Functions |validate_weight, get_weights, generate_data(), import_data, normalize_data, get_stats, apply_weights(), classify_tumor(), plot_distribution, and classify_all() |
|Libraries |Pandas, NumPy, and Matplotlib to organize the data, perform numerical processing, and plot the results.|
|Test and Exception Handling |We used exception handling to deal with missing files, invalid data, invalid weights, missing measurements, and invalid standard deviations. We utilized pytest to test the weighted score calculations and raise errors when there were invalid inputs.|
|Data |Read in the data from the WDBC dataset from the wdbc.data file and exported the classification results to a CSV file called tumor_results.csv.|
|Loops and Conditional Statements |Used for and while loops as well as if, elif, and else statements.|
|Data Structures |Utilzing dictionaries, list, strings, integers, floats, and tuples.|
|Special Methods | Used the __ str__() method can be used to display results in a readable format. The __ eq__() method can compare two classifier objects based on their selected weights.|
|Documentation |We added docstrings, headers, and comments to the modules, classes, and functions.|
|__ name __ |The if __ name__ == "__ main__": statement was used to ensure that the code is only executed when the file is being run directly.|
### How the Project Meets Part 2 Requirements
| Requirement | Implementation | 
| --- | --- |
| List Comprehension | radii = [tumor["Radius"] for tumor in data.values()]|
|Built-in Module: os | if not os.path.isfile(filename): raise FileNotFoundError("Dataset file not found.")|
|Generator Function | The generate_data() function uses the yield command to obtain tumor data one at a time from the dataset|
|Special Function: zip() | for category, value, weight in zip( categories, tumor_values, weight_values):|

## Group Contributions
| Group Member | Email | Main Contributions |
| --- | --- | --- |
| Samantha Mieczkowski | smieczko@stevens.edu | Collaborated on developing the TumorClassifier class in TumorClassifier.py. Contributed in writing the project docstrings and comments and developed the test_TumorClassifier.py testing file. Implemented the list comprehension and built-in os module requirements and added two Pytest test cases.|
| Sakara Hylton El |  shyltone@stevens.edu | Collaborated on developing the TumorClassifier class in TumorClassifier.py. Contributed in writing the project docstrings and comments and developed the testing_generator.py file. Implemented the generator function and zip() function requirements and prepared the project README documentation.|
| Miranda Smith | msmith5@stevens.edu | Developed the import_data.py module, including the data-import functionality. Contributed in writing the project docstrings and comments, developed the main.ipynb notebook, and wrote the TumorWeighter class in TumorWeighter.py.|
### Shared Contributions:
All group members contributed in reviewing, editing, debugging, and refining the project files to improve the program's functionality, organization, and development.
## Project Video

https://www.youtube.com/watch?v=OWNTZPUMaFE
