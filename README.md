# Bank Customer Churn Prediction

Predicts whether a bank customer is likely to leave the bank or stay.

## Workflow
Data Loading → EDA → Preprocessing → Train/Validation/Test Split →
Scaling → Logistic Regression → Threshold Selection → Evaluation → Streamlit App

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Joblib, Streamlit

## Model
- Algorithm: Logistic Regression
- Classification threshold: 0.3 (selected on validation data)

## Results (Test Set)
| Metric    | Score |
|-----------|-------|
| Accuracy  | __ |
| Precision | __ |
| Recall    | __ |
| F1 Score  | __ |
| ROC-AUC   | __ |

## Project Files
- `Customer_Churn_Prediction_Clean.ipynb` : analysis and model training
- `app.py` : Streamlit web app
- `churn_model.pkl` : saved model and scaler
- `requirements.txt` : required libraries

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Live Demo
Add your Streamlit link here
