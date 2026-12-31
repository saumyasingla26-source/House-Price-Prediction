# House Price Prediction

## Project Overview
House Price Prediction is a Machine Learning regression project that predicts residential property prices based on different house features such as living area, overall quality, year built, garage area and other property characteristics.

The project uses Python and Scikit-learn to train and evaluate regression models and Streamlit to provide an interactive prediction application.

## Objectives
- Analyse housing data using Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Identify important features affecting house prices.
- Train and compare Machine Learning regression models.
- Predict house prices based on property features.
- Deploy an interactive application using Streamlit.

## Technologies Used
- Python
- Google Colab
- Kaggle
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Git and GitHub

## Machine Learning Algorithms
- Linear Regression
- Random Forest Regressor

## Project Workflow
1. Dataset collection from Kaggle.
2. Data loading and inspection.
3. Data cleaning and handling missing values.
4. Exploratory Data Analysis.
5. Feature selection and preprocessing.
6. Train-test splitting.
7. Model training.
8. Model evaluation using MAE, RMSE and R² Score.
9. Saving the trained model using Joblib.
10. Creating a Streamlit prediction application.

## Dataset
Source: Kaggle – House Prices: Advanced Regression Techniques

https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data

## Project Structure

```text
House-Price-Prediction/
│
├── app.py
├── house_price_model.pkl
├── requirements.txt
├── README.md
│
└── notebooks/
    └── house_price_prediction.ipynb
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/House-Price-Prediction.git
```

**2. Navigate to the project directory**

```bash
cd House-Price-Prediction
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment**

Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## Model Evaluation
The trained models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

Actual evaluation results will be added after model training.

## Future Improvements
- Hyperparameter tuning.
- Cross-validation.
- Feature importance analysis.
- Improved prediction accuracy.
- Enhanced Streamlit dashboard.
- Deployment on Streamlit Community Cloud.

## Author
MCA Student | Data Science & Machine Learning

## Disclaimer
Predicted prices are estimates based on the dataset and trained model. They should not be considered professional property valuations.