import pandas as pd
import pickle as pk
import streamlit as st

# Load model
with open("model.pkl", "rb") as file:
    model = pk.load(file)

# Load cleaned data
cars_data = pd.read_csv("Cardetails_cleaned.csv")

# Page title
st.title("🚗 Car Price Prediction")
st.write("Enter the car details to predict its selling price.")

# Input fields
name = st.selectbox(
    'Select Car Brand',
    [
        'Maruti', 'Skoda', 'Honda', 'Hyundai', 'Toyota', 'Ford',
        'Renault', 'Mahindra', 'Tata', 'Chevrolet', 'Datsun', 'Jeep',
        'Mercedes-Benz', 'Mitsubishi', 'Audi', 'Volkswagen', 'BMW',
        'Nissan', 'Lexus', 'Jaguar', 'Land', 'MG', 'Volvo', 'Daewoo',
        'Kia', 'Fiat', 'Force', 'Ambassador', 'Ashok', 'Isuzu', 'Opel'
    ]
)

year = st.slider(
    "Car Manufactured Year",
    int(cars_data["year"].min()),
    int(cars_data["year"].max()),
    2018
)

km_driven = st.number_input(
    "Kilometers Driven",
    min_value=0,
    max_value=1000000,
    value=50000
)

fuel = st.selectbox(
    "Fuel Type",
    sorted(cars_data["fuel"].unique())
)

seller_type = st.selectbox(
    "Seller Type",
    sorted(cars_data["seller_type"].unique())
)

transmission = st.selectbox(
    "Transmission",
    sorted(cars_data["transmission"].unique())
)

owner = st.selectbox(
    "Owner",
    sorted(cars_data["owner"].unique())
)

mileage = st.number_input(
    "Mileage",
    min_value=0.0,
    max_value=100.0,
    value=20.0
)

engine = st.number_input(
    "Engine (CC)",
    min_value=0.0,
    max_value=10000.0,
    value=1200.0
)

max_power = st.number_input(
    "Max Power (BHP)",
    min_value=0.0,
    max_value=2000.0,
    value=80.0
)

torque = st.number_input(
    "Torque",
    min_value=0.0,
    max_value=2000.0,
    value=200.0
)

seats = st.number_input(
    "Number of Seats",
    min_value=1.0,
    max_value=20.0,
    value=5.0
)

# Prediction button
if st.button("Predict Car Price"):

    # Create input DataFrame
    input_data = pd.DataFrame(
        [[
            name,
            year,
            km_driven,
            fuel,
            seller_type,
            transmission,
            owner,
            mileage,
            engine,
            max_power,
            torque,
            seats
        ]],
        columns=[
            "name",
            "year",
            "km_driven",
            "fuel",
            "seller_type",
            "transmission",
            "owner",
            "mileage",
            "engine",
            "max_power",
            "torque",
            "seats"
        ]
    )

    # Predict
    car_price = model.predict(input_data)

    # Display prediction
    st.success(
        f"Estimated Car Price: ₹{car_price[0]:,.2f}"
    )