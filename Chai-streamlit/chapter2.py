# Buttons and inputs Type in Streamlit:
# 1. st.button(): A simple button that can trigger an action when clicked.
# 2. st.checkbox(): A checkbox that allows users to select or deselect an option
# 3. st.radio(): A set of radio buttons that allow users to select one option from a list.
# 4. st.selectbox(): A dropdown menu that allows users to select one option from a list.
# 5. st.slider(): A slider that allows users to select a value from a range of values.
# 6. st.number_input(): A numeric input field that allows users to enter a number.
# 7. st.text_input(): A text input field that allows users to enter text.
# 8. st.date_input(): A date input field that allows users to select a date



from datetime import date

import streamlit as st

st.title(" Chai Maker App")
if st.button("Make Chai"):
    st.success("Your chai is being prepared! Enjoy your cup of chai!")

# Checkbox for adding masala to chai
add_masala = st.checkbox("Add Masala")
if add_masala:
    st.write("Masala added to your chai!")

# Radio buttons for tea type
tea_type = st.radio("Select the type of tea:", ["Black Tea", "Green Tea", "Herbal Tea"])
st.write(f"You selected {tea_type} for your chai!")

# Dropdown for flavors
flavors = st.selectbox("choose your flavor:", ["Ginger", "Cardamom", "Tulsi", "Saffron"])
st.write(f"You choice {flavors} was too good!")

# Slider for sugar level
sugar_level = st.slider("Select sugar spoon:", 0, 5, 2) # 2 is your default value
st.write(f"You selected sugar level: {sugar_level} spoon for your chai!")

# Numbers input for number of cups
cups = st.number_input("How many cups of chai do you want?", min_value=1, max_value=10, value=1, key="cups")
st.write(f"You selected {cups} cups of chai!")

# Pure text input for special instructions
name = st.text_input("Enter Your Name")
if name:
    st.write(f"Welcome {name}! Your chai will be ready soon!")

# DOB:
dob = st.date_input(
    "Select DOB",
    min_value=date(2000, 1, 1),
    max_value=date(2036, 12, 31)
) # set range of date input
st.write(f"You date of birth is {dob}!")



