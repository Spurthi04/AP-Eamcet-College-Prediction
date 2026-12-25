import streamlit as st
import pandas as pd
import pickle

# Load saved model and encoders
model = pickle.load(open("college_model.pkl", "rb"))
category_encoder = pickle.load(open("category_encoder.pkl", "rb"))
target_encoder = pickle.load(open("target_encoder.pkl", "rb"))

st.title("APEAMCET College Prediction")
st.write("Predict your most suitable college & branch based on your AP EAMCET rank and category.")

# Input fields
rank = st.number_input("Enter your AP EAMCET Rank", min_value=1, max_value=200000, value=10000, step=1)
category = st.selectbox("Select your Category", category_encoder.classes_)

if st.button("Predict"):
    category_encoded = category_encoder.transform([category])[0]
    input_data = pd.DataFrame([[rank, category_encoded]], columns=['Rank', 'Category'])
    prediction_encoded = model.predict(input_data)[0]
    prediction = target_encoder.inverse_transform([prediction_encoded])[0]
    st.success(f"Recommended College & Branch: **{prediction}**")

st.markdown("---")
st.caption("Built with using Python, Pandas, scikit-learn, and Streamlit")
