# Age Calculator:

import streamlit as st
from datetime import date
st.title("Calculate Your Age")
st.write("Enter your birth date to calculate your age")

# Enter your dob:
dob = st.date_input("Select your birth date", min_value=date(1900, 1, 1), max_value=date.today())
st.write(f"You were born in {dob}!")

# Calculate from current year:

if dob:
    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    st.write(f"🎉 Your age is: {age} years!")