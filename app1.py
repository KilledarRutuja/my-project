import streamlit as st
st.title("some basic commands like slider ,button,etc")
age=st.slider("select your age",1,100)
city=st.selectbox("choose your city",["Pune","Latur","Solapur","Nashik"])
if st.button("submit"):
    st.write(f"Your age is {age} and you live in {city}")