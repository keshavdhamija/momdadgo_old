import streamlit as st
from utils import guides_db
from uuid import uuid4

st.title("Register as a Guide")

with st.form("guide_form"):
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=18, max_value=100)
    city = st.text_input("Your City")
    driving = st.radio("Do you have a driving license?", ["Yes", "No"])
    languages = st.multiselect("Languages you speak", ["English", "French", "Spanish", "Japanese", "Hindi"])

    submitted = st.form_submit_button("Register")
    if submitted:
        if not name:
            st.error("Name is required.")
        elif not languages:
            st.error("At least one language is required.")
        elif not city:
            st.error("City is required.")
        else:
            guide_data = {
                "id": str(uuid4()),
                "name": name,
                "age": age,
                "city": city,
                "driving": driving,
                "languages": languages
            }
            guides_db.insert(guide_data)
            st.success("You have been registered as a guide!")
