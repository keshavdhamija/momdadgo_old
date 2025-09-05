import streamlit as st

st.set_page_config(page_title="momdadgo", page_icon="🧳", layout="centered")

st.title("momdadgo - Helping Parents Travel Comfortably")

st.write("Welcome! Choose an option below:")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Plan a Trip"):
        st.switch_page("pages/Plan_a_Trip.py")

with col2:
    if st.button("View Saved Trips"):
        st.switch_page("pages/View_Saved_Trips.py")

with col3:
    if st.button("Register as a Guide"):
        st.switch_page("pages/Register_as_a_Guide.py")
