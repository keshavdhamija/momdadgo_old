import streamlit as st
from utils import trips_db, guides_db

st.title("Saved Trips")

trips = trips_db.all()
guides = guides_db.all()
if not trips:
    st.info("No trips saved yet.")
else:
    for trip in trips:
        st.write(f"**Origin:** {trip['origin']}")
        st.write(f"**Destination:** {trip['destination']}")
        st.write(f"**Dates:** {trip['start_date']} → {trip['end_date']}")
        st.write(f"**Guide:** {[g['name'] for g in guides if g['id'] == trip['guide']]}")
        st.write("**Travellers:**")
        for t_name, t_info in trip["travellers"].items():
            st.write(f"{t_name}: {t_info['name']}, Age {t_info['age']}, Contact {t_info['contact']}")
        st.write("---")
