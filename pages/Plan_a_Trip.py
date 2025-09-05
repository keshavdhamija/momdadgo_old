import streamlit as st
from datetime import date
from utils import Preferences, Traveller, trips_db, guides_db

st.title("Plan a Trip")
guides = guides_db.all()

if not guides:
    st.info("No guides available yet.")

with st.form("trip_form"):
    origin = st.text_input("Origin City")
    destination = st.text_input("Destination City")

    # Filter guides by destination city
    guide_options = [g for g in guides if g["city"] == destination]

    # Add placeholder option
    guide_labels = ["-- Select a Guide --"] + [
        f'{g["name"]}, Can drive? {g["driving"]}, Speaks: {g["languages"]}'
        for g in guide_options
    ]
    guide_ids = [None] + [g['id'] for g in guide_options]

    selected_guide_index = st.selectbox(
        'Select a Guide',
        options=range(len(guide_labels)),
        format_func=lambda i: guide_labels[i]
    )
    selected_guide_id = guide_ids[selected_guide_index]

    start_date = st.date_input("Start Date", min_value=date.today())
    end_date = st.date_input("End Date", min_value=start_date)
    num_travellers = st.number_input("Number of Travellers", min_value=1, max_value=5, value=2)

    travellers = []
    for i in range(num_travellers):
        st.subheader(f"Traveller {i+1}")
        name = st.text_input("Name", key=f"name_{i}")
        age = st.number_input("Age", min_value=18, key=f"age_{i}")
        contact = st.text_input("Contact", key=f"contact_{i}")
        vegan = st.checkbox("Vegan", key=f"vegan_{i}")
        smoking = st.checkbox("Smoking", key=f"smoking_{i}")
        alcohol = st.checkbox("Alcohol", key=f"alcohol_{i}")
        medication = st.checkbox("Takes Medication", key=f"medication_{i}")

        prefs = Preferences(vegan, smoking, alcohol, medication)
        travellers.append(Traveller(name, age, contact, prefs))

    submitted = st.form_submit_button("Submit Trip")

    if submitted:
        errors = []
        if not origin:
            errors.append("Origin city is required.")
        if not destination:
            errors.append("Destination city is required.")
        if not selected_guide_id:
            errors.append("Please select a guide.")
        for i, t in enumerate(travellers):
            if not t.name:
                errors.append(f"Traveller {i+1} name is required.")
            if not t.contact:
                errors.append(f"Traveller {i+1} contact is required.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            trip_data = {
                "origin": origin,
                "destination": destination,
                "guide": selected_guide_id,
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
                "travellers": {f"Traveller_{i+1}": t.to_dict() for i, t in enumerate(travellers)}
            }
            trips_db.insert(trip_data)
            st.success("Trip submitted successfully!")
