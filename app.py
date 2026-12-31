
import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature columns
model = joblib.load("house_price_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# Application title
st.title("🏠 House Price Prediction")
st.write("Predict the estimated price of a residential property using Machine Learning.")

st.divider()

st.subheader("Enter Property Details")

# Identify house type columns
type_columns = [col for col in feature_columns if col.startswith("type_")]

# House type selection
selected_type = "Baseline / Other"

if type_columns:
    type_options = ["Baseline / Other"] + [
        col.replace("type_", "") for col in type_columns
    ]

    selected_type = st.selectbox(
        "Property Type",
        type_options
    )

# Input fields
input_data = {}

col1, col2 = st.columns(2)

numeric_columns = [
    col for col in feature_columns
    if col not in type_columns
]

with st.form("house_prediction_form"):

    col1, col2 = st.columns(2)

    for i, feature in enumerate(numeric_columns):
        with col1 if i % 2 == 0 else col2:
            input_data[feature] = st.number_input(
                feature.replace("_", " ").title(),
                min_value=0.0,
                value=0.0,
                step=1.0
            )

    # Encode property type
    for feature in type_columns:
        input_data[feature] = int(
            feature == "type_" + selected_type
        )

    predict_button = st.form_submit_button(
        "Predict House Price",
        use_container_width=True
    )

# Prediction
if predict_button:

    input_df = pd.DataFrame(
        [input_data],
        columns=feature_columns
    )

    prediction = model.predict(input_df)[0]

    st.divider()

    st.success("House Price Prediction Completed!")

    st.subheader("Estimated House Price")

    st.metric(
        label="Predicted Property Price",
        value=f"${prediction:,.2f}"
    )

    st.write("### Property Details")
    st.dataframe(input_df, use_container_width=True)

st.divider()

st.caption(
    "House Price Prediction | Machine Learning Project | "
    "Model: Gradient Boosting Regressor"
)

st.caption(
    "Disclaimer: Predicted prices are estimates and should not "
    "be considered professional property valuations."
)
