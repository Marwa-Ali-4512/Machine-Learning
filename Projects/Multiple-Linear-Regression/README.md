Multiple Linear Regression
About
This project implements Multiple Linear Regression from scratch using Python and NumPy to predict income based on age and experience.
Dataset
File: `multiple_linear_regression_dataset.csv`
Features: Age and Experience
Target: Income
20 records, split into 80% training and 20% testing data.
What I Did
Loaded and explored the dataset using Pandas.
Scaled the input features using StandardScaler.
Created the hypothesis and regularized cost functions.
Implemented gradient descent for 500 iterations.
Tested regularization values (lambda = 0.5, 1, and 1.5).
Compared the custom model with Scikit-learn Linear Regression.
Results
Test MSE from the saved notebook:
Model	Test MSE
Custom Regression (lambda = 0.5)	665730.84
Custom Regression (lambda = 0)	662684.25
Scikit-learn Linear Regression	753796.77
The custom model without regularization had the lowest test MSE in this experiment.
Tools
Python, NumPy, Pandas, Matplotlib, Scikit-learn, Jupyter Notebook.
How to Run
Keep the CSV file in the same folder as the notebook.
Open `multiple linear regression .ipynb` in Jupyter Notebook.
Run the cells from top to bottom.
