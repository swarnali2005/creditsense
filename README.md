# CreditSense

CreditSense is an AI-powered Credit Scoring System designed to predict whether a customer is a Good or Bad credit risk using Machine Learning techniques.

The project analyzes financial history, loan details, and credit behavior to evaluate creditworthiness and classify credit risk in real time.

## Features
- Credit Risk Prediction
- Good/Bad Risk Classification
- Machine Learning-Based Scoring
- Interactive Streamlit Web Application
- Data Visualization and Exploratory Data Analysis
- Feature Importance Analysis
- Real-Time Prediction System

## Machine Learning Models Used
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- XGBoost Classifier

## Evaluation Metrics
The models were evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Streamlit
- Pickle
- Jupyter Notebook
- SMOTE (Imbalanced-learn)

## 📁 Project Structure

```text
CreditSense/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── german_credit_data.csv
│
├── models/
│   ├── creditsense_model.pkl
│   └── creditsense_scaler.pkl
│
├── notebooks/
│   └── creditsense_model.ipynb
│
├── reports/
│   ├── credit_risk_distribution.png
│   ├── age_distribution.png
│   ├── credit_amount_by_risk.png
│   ├── confusion_matrix.png
│   ├── feature_importance.png
│   └── model_comparison.png
│
└── screenshots/
    ├── app_screenshot.png
    └── app_result.png
```
## Dataset
The dataset contains financial and behavioral information such as:
- Age
- Sex
- Job Type
- Housing Status
- Saving Accounts
- Checking Account
- Credit Amount
- Duration
- Purpose
- Target Variable (Risk: Good/Bad)

## Exploratory Data Analysis (EDA)
Performed:
- Distribution Analysis of Credit Risk
- Age Distribution of Applicants
- Credit Amount by Risk Analysis
- Feature Importance Visualization
- Model Comparison Analysis

## Data Preprocessing
Steps included:
- Handling Missing Values
- Feature Engineering (Risk Column Creation)
- Label Encoding of Categorical Variables
- Handling Imbalanced Data using SMOTE
- Feature Scaling using StandardScaler
- Train-Test Splitting (80/20)

## Streamlit Web Application
The Streamlit application allows users to:
- Enter financial details of an applicant
- Predict credit risk instantly
- View Good or Bad risk classification
- View prediction probability

## How to Run the Project

Step 1 - Clone Repository
git clone https://github.com/yourusername/creditsense.git

Step 2 - Navigate to Project Folder
cd creditsense

Step 3 - Create Virtual Environment
python -m venv venv

Step 4 - Activate Environment (Windows)
venv\Scripts\activate

Step 5 - Install Requirements
pip install -r requirements.txt

Step 6 - Run Streamlit Application
streamlit run app.py

## Model Performance
| Model | Accuracy | Precision | Recall | F1 Score | ROC AUC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | 78.75% | 74.51% | 85.71% | 79.72% | 90.13% |
| Decision Tree | 89.01% | 88.15% | 89.47% | 88.81% | 94.66% |
| Random Forest | 90.11% | 91.41% | 87.97% | 89.66% | 96.89% |
| XGBoost | 93.77% | 92.03% | 95.49% | 93.73% | 98.49% |

XGBoost achieved the best overall performance with:
- Accuracy: 93.77%
- ROC AUC Score: 98.49%

making it highly suitable for credit risk classification tasks.

## Screenshots
The reports/ folder contains:
- Streamlit Interface
- Prediction Results
- Credit Risk Distribution
- Feature Importance Analysis
- Model Accuracy Comparison
- Confusion Matrix

## Future Improvements
Possible future enhancements include:
- Deep Learning Integration
- SHAP Explainability
- Cloud Deployment
- User Authentication
- Real-Time API Integration
- Loan Recommendation System

## Conclusion
CreditSense demonstrates a complete end-to-end Machine Learning workflow including:
- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Model Training and Evaluation
- Interactive Deployment via Streamlit

The project highlights the practical application of AI and Machine Learning
in financial risk assessment and intelligent credit scoring systems.
