import streamlit as st
import joblib
import pandas as pd

# Load model and column names
model = joblib.load("energy_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.title("🔋 Solar Power Generation Predictor")
st.write("Enter the environmental inputs to predict power generation:")

# Collect user inputs
input_data = []
all_zeros = True  # Flag to detect if all values are 0

for col in model_columns:
    val = st.number_input(f"{col}", value=0.0, format="%.2f")
    input_data.append(val)
    if val != 0.0:
        all_zeros = False

# Predict only if user clicks and input is not all zeros
if st.button("Predict Power Generation"):
    if all_zeros:
        st.warning("⚠️ Please enter valid values before predicting.")
    else:
        input_df = pd.DataFrame([input_data], columns=model_columns)
        st.write("📥 Input to model:")
        st.dataframe(input_df)

        prediction = model.predict(input_df)[0]
        st.write(f"🔍 Predicted Power: {prediction:.2f} units")

        if prediction > 1.0:
            st.success("🔋 Power is likely to be generated!")
        else:
            st.warning("⚠️ No significant power generation expected.")
