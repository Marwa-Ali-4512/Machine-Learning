# Random Forest Experiments

## About

This project explores Random Forest classification and compares it with Decision Tree and Support Vector Machine (SVM) on classification datasets.

## 1\. Heart Disease Dataset

* File: `heart\_cleveland\_upload.csv`
* 297 records and 13 input features.
* Target column: `condition`.
* Data split: 80% training and 20% testing, using stratification.

Saved notebook results:

|Model|Test Accuracy|
|-|-:|
|Decision Tree|78.33%|
|Random Forest|88.33%|
|SVM|90.00%|

The notebook also tests Random Forest with different numbers of trees.

## 2\. Intel Image Classification Dataset

The dataset contains six classes: buildings, forest, glacier, mountain, sea, and street.

* Training images: 14,034
* Testing images: 3,000
* Images are resized to 64 × 64 pixels and flattened before training.

Saved notebook results:

|Model|Test Accuracy|
|-|-:|
|Random Forest|60.10%|
|Decision Tree|42.80%|

The notebook also contains code for SVM on the image dataset, but its result is not saved in the uploaded notebook, so no SVM accuracy is reported here.

## Tools

Python, Pandas, NumPy, OpenCV, Matplotlib, Scikit-learn, Jupyter Notebook.

## How to Run

1. Keep `heart\_cleveland\_upload.csv` in the same folder as the notebook.
2. Extract the Intel Image Classification dataset.
3. Update the dataset paths in the notebook for your computer.
4. Install the required libraries if they are not already installed.
5. Run the cells.



