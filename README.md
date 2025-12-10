# 🏡 **Islamabad House Price Prediction using KNN Model**

This project focuses on building a machine learning system that predicts **house prices in Islamabad** based on real estate features such as property type, location, number of bedrooms, bathrooms, and area size. The goal is to help users estimate market prices quickly and interactively through a **Streamlit web app**.

---

## 📊 **1. Dataset Overview**

The dataset contains property listings from different sectors of Islamabad.
Typical columns include:

* **property_type** – House, Flat, Upper Portion, etc.
* **price** – Target variable (what we predict)
* **location** – Islamabad sectors (G-10, F-7, DHA, etc.)
* **city** – Mostly Islamabad
* **baths** – Number of bathrooms
* **bedrooms** – Number of bedrooms
* **Area_in_Marla** – House size in Marla
* **purpose** – Rent or Sale

Before training the ML model, the dataset is cleaned by fixing missing values, encoding categories, and scaling numeric features.

---

## 🧹 **2. Data Preprocessing**

To prepare the dataset for machine learning, the following steps were performed:

### ✔ **Label Encoding**

Categorical features like **location**, **property_type**, and **purpose** were converted to numerical values using `LabelEncoder()`.

### ✔ **Feature Scaling**

Since KNN is a distance-based algorithm, all numeric columns were scaled using **StandardScaler()** to improve accuracy.

### ✔ **Train-Test Split**

The dataset was divided into:

* **70%** → Training
* **30%** → Testing

This ensures the model is evaluated on unseen data.

---

## 🤖 **3. KNN Regression Model**

A **K-Nearest Neighbors Regressor** is used to predict house prices.

Why KNN?

* Simple and effective for tabular, structured datasets
* Works well when similar inputs have similar outputs
* Easy to interpret

Model used:

```
KNeighborsRegressor(n_neighbors=5, weights='distance')
```

After training, the model was evaluated using:

* **R² Score**
* **Mean Absolute Error (MAE)**

Finally, the model and scaler were **saved using joblib** for reuse inside the Streamlit app.

---

## 🖥 **4. Streamlit Web Application**

To make the project user-friendly, a simple **Streamlit UI** was created.

### Streamlit Features:

* Input fields for:

  * Property type
  * Location
  * Bedrooms
  * Bathrooms
  * Area in Marla
  * Purpose
* Backend loads:

  * Trained **KNN model**
  * Saved **scaler**
  * Saved **label encoders**

### Output:

* When the user submits the form, Streamlit displays the **predicted house price** in a clean interface.

The app allows anyone to interact with the model in real time without needing Python knowledge.

---

## 🚀 **5. Final Outcome**

This project demonstrates an end-to-end workflow of:

1. **Data cleaning and preprocessing**
2. **Training a KNN regression machine learning model**
3. **Saving the model pipeline**
4. **Creating a fully interactive Streamlit web app**

The system can be extended with:

* More algorithms
* Interactive maps
* API deployment
* Real-time scraping