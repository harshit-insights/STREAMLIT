# Layouts:
import streamlit as st

st.title(" Layouts in Streamlit")

# for making columns:
col1, col2 = st.columns(2) # 2 is no of columns you want
with col1:
    st.header("Masla Chai")
    st.image("https://shivanilovesfood.com/wp-content/uploads/2022/08/Chai-6.jpg", width=200)
    Vote1 = st.button("Vote for Masala Chai")
with col2:
    st.header("Adrakh Chai")
    st.image("https://shivanilovesfood.com/wp-content/uploads/2022/08/Chai-6.jpg", width=200)
    Vote2 = st.button("Vote for Adrakh Chai")

if Vote1:
    st.success("Thanks for voting Masala Chai!")

elif Vote2:
    st.success("Thanks for voting Adrakh Chai!")

# Side Bar:
name = st.sidebar.text_input("Enter your name:")
tea  = st.sidebar.selectbox("Select your favorite tea:", ["Masala Chai", "Adrakh Chai"])

st.write(f"Welcome {name}! Your favorite tea is {tea}. Enjoy your cup of tea!")


# Expander:
with st.expander("show chai making Instructions:"):
    st.write("""
                1. Boil water with tea leaves and spices.
                2. Add milk and sugar to taste.
                3. Simmer for a few minutes until the flavors are well blended.
                4. Strain the chai into cups and serve hot.
                5. Enjoy your delicious cup of chai!""")

# Markdown:
st.markdown("# Welcome to Chai Streamlit App!")
st.markdown('> This app is designed to help you explore the world of chai and create your perfect cup of tea. Whether you prefer a classic masala chai or a refreshing ginger chai, this app has got you covered. Use the various features and options to customize your chai experience and enjoy a delicious cup of tea!')
