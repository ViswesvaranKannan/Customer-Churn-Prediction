

##  Customer Churn Prediction
A machine learning-powered web application that predicts whether a telecom customer is likely to
churn (leave the service) based on customer demographics, subscription details, and billing
information.
Built using Python, Scikit-Learn, and Streamlit with an end-to-end workflow covering data
preprocessing, exploratory data analysis, model training, evaluation, and deployment.
##  Project Overview
Customer churn is one of the biggest challenges faced by subscription-based businesses. Acquiring new
customers is often more expensive than retaining existing ones.
This project helps identify customers who are at risk of leaving by analyzing customer characteristics
and predicting churn probability.
The final solution includes:
Data cleaning and preprocessing
Exploratory Data Analysis (EDA)
Feature engineering
Machine Learning model development
Model evaluation and comparison
Streamlit web application deployment
##  Dataset
## Dataset: Telco Customer Churn Dataset
The dataset contains customer information such as:
Customer tenure
Monthly charges
Contract type
Internet service type
Payment method
Senior citizen status
Additional telecom services
Churn status
## Target Variable:
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## 1

## Churn
1 → Customer churned
0 → Customer retained
##  Exploratory Data Analysis
Performed detailed EDA to understand customer behavior and churn patterns.
## Key Insights
Customers with shorter tenure were more likely to churn.
Month-to-month contracts had significantly higher churn rates.
Customers using Fiber Optic internet showed higher churn rates.
Electronic check users were more likely to churn.
Long-term contracts reduced churn significantly.
Visualizations created:
Churn distribution
Contract type vs Churn
Internet service vs Churn
Monthly charges distribution
Correlation analysis
## ⚙️ Data Preprocessing
## Steps Performed
Removed unnecessary columns
Converted categorical variables using One-Hot Encoding
Handled missing values in TotalCharges
Converted target variable into binary format
Feature scaling using StandardScaler
## 烙 Machine Learning Model
## Initial Model
A Logistic Regression model was trained using all available engineered features.
## Performance:
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## 2

## Accuracy: 80.7%
The model achieved strong overall performance but required many input features for deployment.
##  Deployment Optimization
During deployment, it was discovered that the web application only collected a subset of the features
used during training.
To improve usability and prediction reliability:
Reduced the feature set from 30 features to 10 key features
Retrained the model specifically for deployment
Simplified user inputs
Maintained similar model performance
## Deployment Features
## Senior Citizen
## Tenure
## Monthly Charges
## Internet Service Type
## Contract Type
## Payment Method
## Deployment Model Performance
## Accuracy: 79.2%
Only a 1.5% reduction in accuracy while significantly improving usability.
##  Model Evaluation
## Classification Report
## Accuracy: 79.2%
Precision (Churn): 63%
Recall (Churn): 52%
F1-Score (Churn): 57%
## Example Predictions
High-Risk Customer:
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## 3

## Tenure: 2 Months
Contract: Month-to-Month
## Internet: Fiber Optic
## Payment: Electronic Check
## Churn Probability: 74.11%
Low-Risk Customer:
## Tenure: 60 Months
## Contract: Two Year
Internet: DSL
Payment: Credit Card (Automatic)
## Churn Probability: 1.82%
##  Streamlit Application
The final application allows users to:
Enter customer details
Predict churn probability
View customer risk level
Receive recommended retention actions
## Risk Categories
##  Low Risk Customer
##  Medium Risk Customer
##  High Risk Customer
## ️ Technologies Used
## Programming Language
## Python
## Libraries
## Pandas
NumPy
Scikit-Learn
## Joblib
## Streamlit
## •
## •
## •
## •
## •
## •
## •
## •
## •
## •
## 4

## Machine Learning
## Logistic Regression
StandardScaler
## Visualization
## Matplotlib
## Seaborn
##  Project Structure
Customer-Churn-Prediction/
## │
├── data/
│   └── telco_customer_churn.csv
## │
├── notebooks/
│   └── churn_analysis.ipynb
## │
├── models/
│   ├── churn_model_deploy.pkl
│   ├── scaler_deploy.pkl
│   └── feature_names_deploy.pkl
## │
├── app/
│   └── streamlit_app.py
## │
├── requirements.txt
## │
└── README.md
▶️ How to Run
## Clone Repository
gitclone<repository-url>
cdCustomer-Churn-Prediction
## Install Dependencies
pipinstall-rrequirements.txt
## •
## •
## •
## •
## 5

## Run Application
streamlitrunapp/streamlit_app.py
##  Key Learnings
Through this project, I gained practical experience in:
Data Cleaning and Preprocessing
## Exploratory Data Analysis
## Feature Engineering
## Logistic Regression
## Model Evaluation
## Model Deployment
## Streamlit Application Development
Real-world ML Debugging and Feature Selection
One key lesson learned was the importance of aligning deployment inputs with training features. A
deployment-specific model was developed to improve usability while maintaining strong predictive
performance.
## ‍ Author
## Viswesvaran Kannan
Aspiring AI Engineer | Data Analyst
Focused on Machine Learning, Data Analytics, and AI Application Development.
## •
## •
## •
## •
## •
## •
## •
## •
## 6