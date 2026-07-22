# students_performanceanalysis
```tree
project_root/
│
├── config/
│   └── config.yaml
├── artifacts/
│    ├──preprocessor/
│    │   └── preprocessor.pkl
│    ├──models/
│    │   └── linear_regression_model.pkl
│    └──dataingestion/
│        └── dataset.zip
├── data/
│    ├──processed_data/
│    │   └── processed_data.csv
│    ├──rawdata/
│    |   └── studentsperformance.csv
     ├──transformed/
│        └── transformed_data.csv
├── src/
│   ├── __init__.py
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── dataingestion.py
│   │   ├── datapreprocessing.py
│   │   └── datatransformation.py
│   │   └── modeltraining.py
         
│   │
│   ├── pipelines/
│   │   ├── __init__.py
│   │   ├── dataingestionpipeline.py
│   │   ├── datapreprocessingpipeline.py
│   │   ├── datatransformationpipeline.py
│   │   └── modeltrainingpipeline.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       └── exception.py
│
├── webapp/
│   ├── __init__.py
│   ├── app.py
│   └── templates/
│       └── index.html
├── trash/
│   ├──test.ipynb
│
├── README.md
├── setup.py
└── requirements.txt
└── templates.py

```

# Student Performance Analysis and Prediction

## Project Overview

This project is a Machine Learning based web application that predicts a student's average performance score based on demographic and academic-related features.

The project implements an end-to-end ML pipeline:

- Data ingestion
- Data preprocessing
- Data transformation
- Model training
- Model saving
- Prediction using Flask web application


## Dataset

Dataset used:

**Students Performance in Exams**

Source:
Kaggle - spscientist/students-performance-in-exams


The dataset contains student information such as:

- Gender
- Race/Ethnicity
- Parental level of education
- Lunch type
- Test preparation course
- Math score
- Reading score
- Writing score


## Machine Learning Workflow

### 1. Data Ingestion

The dataset is downloaded and extracted into the project.

Tasks performed:

- Download dataset from Kaggle
- Extract ZIP file
- Store raw CSV data


### 2. Data Preprocessing

The preprocessing stage performs:

- Loading raw CSV data
- Removing duplicate records
- Handling missing values
- Cleaning column names


### 3. Data Transformation

The transformation stage performs:

- One-hot encoding of categorical variables:
    - Gender
    - Race/Ethnicity
    - Parental level of education
    - Lunch
    - Test preparation course

- Creation of average score feature using: 
      - average_score = (math score + reading score + writing score) / 3


- Saving the trained preprocessing object using Joblib


### 4. Model Training

Machine learning algorithm used:

**Linear Regression**

The model is trained using transformed numerical features and saved as a serialized model object.


### 5. Prediction Application

A Flask web application is developed to provide predictions.

The application:

- Accepts student details through an HTML form
- Loads the saved preprocessing object
- Applies required transformations
- Loads the trained Linear Regression model
- Predicts the expected average score
- Displays the prediction result


## Technologies Used

### Programming Language

- Python


### Libraries

- Pandas
- NumPy
- Scikit-learn
- Joblib
- PyYAML
- Flask


## Installation

Clone the repository:

```bash
git clone <repository-url>