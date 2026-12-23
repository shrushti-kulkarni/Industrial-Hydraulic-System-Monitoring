# Industrial Hydraulic System Condition Monitoring Using Machine Learning

## Project Overview
This project uses Machine Learning to classify internal
pump leakage conditions in an industrial hydraulic system.

It uses real-world sensor data from the UCI Condition
Monitoring of Hydraulic Systems dataset.

## Objective
To classify hydraulic pump conditions into three categories:
- No Leakage
- Weak Leakage
- Severe Leakage

## Dataset
- Source: UCI Machine Learning Repository
- 2,205 hydraulic system cycles
- 17 sensor datasets
- 85 extracted statistical features

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Classifier
- Streamlit
- Google Colab

## Methodology
1. Data collection and exploration
2. Sensor data preprocessing
3. Statistical feature extraction
4. Train-test splitting
5. Random Forest model training
6. Model evaluation
7. Feature importance analysis
8. Streamlit application development

## Model Performance
Random Forest Classifier:
- Accuracy: 99.77% on a random test split
- Evaluation: Precision, Recall, F1-score
- Confusion Matrix

Note: This is a preliminary random holdout
evaluation. Further block-based validation is
required before claiming real-world performance.

## Application
The Streamlit interface accepts a CSV containing
85 extracted sensor features and displays pump
leakage classifications.

## Project Structure
- app.py
- Industrial_Hydraulic_System_ML.ipynb
- hydraulic_pump_model.pkl
- hydraulic_feature_names.pkl
- sample_hydraulic_data.csv
- requirements.txt
- screenshots/

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Author
Shrushti Kulkarni

## Dataset

This project uses the Condition Monitoring of Hydraulic Systems dataset from the UCI Machine Learning Repository.

**Dataset Source:**
https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems

### Dataset Information
- 2,205 hydraulic system cycles.
- 17 sensor measurement files.
- 1 profile file containing operating condition labels.

### Target Classes
- No Leakage
- Weak Leakage
- Severe Leakage

## Project Screenshots

### Model Accuracy
![Model Accuracy](01_model_accuracy.png.png)

### Confusion Matrix
![Confusion Matrix](02_confusion_matrix.png.png)

### Feature Importance
![Feature Importance](03_feature_importance.png)

### Streamlit Application
![Streamlit Predictions](04_streamlit_predictions.png)

