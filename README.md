
# Bank Customer Churn Prediction

A Machine Learning project that predicts whether a bank customer is likely to leave the bank or stay. The project uses Logistic Regression and provides an interactive web application built with Streamlit.

## 🚀 Live Demo

**Try the application here:**
[https://smart-churn-analytics.streamlit.app/](https://smart-churn-analytics.streamlit.app/)

## 📌 Project Overview

Customer churn is an important challenge for banks. Identifying customers who are likely to leave can help banks improve customer retention.

This project analyzes customer data, trains a machine learning model, and predicts the probability of customer churn.

## 🔄 Workflow

Data Loading → Exploratory Data Analysis → Data Preprocessing → Train/Validation/Test Split → Feature Scaling → Logistic Regression → Threshold Selection → Model Evaluation → Streamlit Deployment

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## 🤖 Model Details

- **Algorithm:** Logistic Regression
- **Classification Threshold:** 0.3
- **Threshold Selection:** Based on validation-set F1 Score
- **Data Splitting:** Stratified Train/Validation/Test Split

## 📊 Model Performance

Evaluated on the unseen test dataset.

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 80.62% |
| Precision | 53.64% |
| Recall    | 61.91% |
| F1 Score  | 57.48% |
| ROC-AUC   | 81.45% |

## 📁 Project Structure

```text
bank-churn-prediction/
│
├── Customer_Churn_Prediction
├── app.py
├── churn_model.pkl
├── requirements.txt
└── README.md
```

## 💻 Run Locally

1. Clone the repository:

```bash
https://github.com/thekhushbooyadav1
```

2. Navigate to the project folder:

```bash
cd bank-churn-prediction
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## 🔮 Future Improvements

- Experiment with additional machine learning algorithms.
- Improve model performance through hyperparameter tuning.
- Add feature importance analysis.
- Improve the interactive prediction dashboard.

## 👩‍💻 Author

**Khushboo Yadav**

Machine Learning | Python | Data Science
