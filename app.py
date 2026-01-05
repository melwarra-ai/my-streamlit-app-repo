import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, world!")

# Add this new code:
st.subheader("This is a new section!")
name = st.text_input("What's your name?")
if name:
    st.write(f"Hello, {name}!")
    