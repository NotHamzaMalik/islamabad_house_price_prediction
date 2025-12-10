import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Islamabad House Price Predictor")

@st.cache_resource
def load_data():
    try:
        model = joblib.load('models/house_model.pkl')
        scaler = joblib.load('models/scaler.pkl')
        loc = joblib.load('models/location.pkl')
        type = joblib.load('models/type.pkl')
        purp = joblib.load('models/purpose.pkl')
        return model, scaler, loc, type, purp
    except:
        return None, None, None, None, None

model, scaler, loc, type, purp = load_data()

st.title(" Islamabad House Price Prediction")
st.markdown("---")
st.markdown("<h1><b>Made by Hamza Malik</b></h1>", unsafe_allow_html=True)



if model is None:
    st.error("Model files missing.")
else:
    st.sidebar.header("Property Details")

    location = st.sidebar.selectbox("Location", sorted(list(loc.classes_)))
    p_type = st.sidebar.selectbox("Property Type", list(type.classes_))
    purpose = st.sidebar.selectbox("Purpose", list(purp.classes_))

    col1, col2 = st.sidebar.columns(2)
    with col1:
        beds = st.number_input("Bedrooms", 1, 15, 3)
    with col2:
        baths = st.number_input("Bathrooms", 1, 10, 2)

    area_marla = st.sidebar.number_input("Area (Marla)", 1, 500, 10)

    if st.sidebar.button("Predict Price"):
        loc_num = loc.transform([location])[0]
        type_num = type.transform([p_type])[0]
        purp_num = purp.transform([purpose])[0]

        area_sqft = area_marla * 272.25

        data_scaled = scaler.transform([[area_sqft, beds, baths]])

        final_input = np.array([[
            type_num,
            loc_num,
            purp_num,
            data_scaled[0][1],
            data_scaled[0][2],
            data_scaled[0][0]
        ]])

        price = model.predict(final_input)[0]

        st.success(f"Estimated Price: PKR {int(price):,}")
