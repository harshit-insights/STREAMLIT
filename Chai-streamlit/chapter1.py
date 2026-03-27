import streamlit as st
st.title("Hello Chai App")
st.subheader("Brewed with streamlit")
st.text("welcome to your 1st chai app")
st.write("choose your favorite flavor of chai")

Chai= st.selectbox("Select a chai flavor:", ["Masala Chai", "Ginger Chai", "Cardamom Chai", "Tulsi Chai", "Saffron Chai"])
st.write(f"You choose {Chai}.Excellent choice")

st.success("your chai is being prepared!")


# Assignment make same as for programming language

import streamlit as st
st.title("Choose your favorite programming language")
st.subheader("Go For it!")
st.text("Select your favorite programming language from the options below")
programming_language = st.selectbox("Select a programming language:", ["Python", "JavaScript", "Java", "C++", "Ruby"])
st.write(f"You chose {programming_language} Great choice!")
st.success("Happy coding with your favorite programming language!")