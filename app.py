import streamlit as st

# Title
st.title("My Lab 5 Streamlit App")

# Input section
name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=0, max_value=120)

# Store data (simple list for demo)
if "data" not in st.session_state:
    st.session_state.data = []

# Button to add data
if st.button("Add Data"):
    if name:
        st.session_state.data.append({"Name": name, "Age": age})
        st.success("Data added!")

# Display data
st.subheader("Stored Data")
st.write(st.session_state.data)
