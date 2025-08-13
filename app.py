import streamlit as st
import json

# Load the cleaned data
with open("symptom_details_clean.json", "r", encoding="utf-8") as f:
    symptoms_data = json.load(f)

st.set_page_config(page_title="Symptom Checker", layout="wide")

st.title("🩺 Symptom Checker")
st.write("Search for a symptom to see details from MedlinePlus.")

# Search bar
search_term = st.text_input("Enter a symptom:")
matches = [sym for sym in symptoms_data if search_term.lower() in sym.lower()] if search_term else []

if matches:
    selected_symptom = st.selectbox("Select a symptom:", matches)
    if selected_symptom:
        data = symptoms_data[selected_symptom]
        st.subheader(selected_symptom)
        st.markdown(f"**URL:** [Click here]({data['url']})")
        st.write(data["summary"])

        # Display sections
        for section, content in data["sections"].items():
            with st.expander(section.replace("_", " ").title()):
                if isinstance(content, list):
                    for item in content:
                        st.markdown(f"- {item}")
                else:
                    st.write(content)
elif search_term:
    st.warning("No matching symptoms found.")
else:
    st.info("Type in the search bar to begin.")

