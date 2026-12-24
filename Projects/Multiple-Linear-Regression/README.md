# \# Multiple Linear Regression

# 

# \## About

# This project implements Multiple Linear Regression from scratch using Python and NumPy to predict income based on age and experience.

# 

# \## Dataset

# \- \*\*File:\*\* `multiple\_linear\_regression\_dataset.csv`

# \- \*\*Features:\*\* Age and Experience

# \- \*\*Target:\*\* Income

# \- \*\*Records:\*\* 20

# \- \*\*Train-Test Split:\*\* 80% training and 20% testing

# 

# \## What I Did

# \- Loaded and explored the dataset using Pandas.

# \- Scaled input features using StandardScaler.

# \- Created hypothesis and regularized cost functions.

# \- Implemented gradient descent for 500 iterations.

# \- Tested regularization values (λ = 0.5, 1, and 1.5).

# \- Compared the custom implementation with Scikit-learn Linear Regression.

# 

# \## Results

# 

# Test MSE from the notebook:

# 

# | Model | Test MSE |

# |---|---:|

# | Custom Regression (λ = 0.5) | 665730.84 |

# | Custom Regression (λ = 0) | 662684.25 |

# | Scikit-learn Linear Regression | 753796.77 |

# 

# The custom model without regularization achieved the lowest test MSE in this experiment.

# 

# \## Tools

# Python, NumPy, Pandas, Matplotlib, Scikit-learn, Jupyter Notebook.

# 

# \## How to Run

# 1\. Keep the CSV file in the same folder as the notebook.

# 2\. Open the notebook in Jupyter Notebook.

# 3\. Run the cells from top to bottom.

