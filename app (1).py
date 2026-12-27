import streamlit as st

from physiology_dictionary import get_definition

st.title("Physiology Dictionary")

term = st.text_input("Enter a physiology term").strip()
if term:
    with st.spinner("Searching..."):
        st.write(get_definition(term))

st.subheader("3D structures")
MODELS = {
    "Muscles": "31b40fd809b14665b93773936d67c52c",
    "Blood vessels": "0caae8f894cc40b69f3f78adf14b9665",
    "Muscle attachments": "5f2a69f2b0cc47c2ab9853cabdea881f",
}
choice = st.selectbox("Choose a system", list(MODELS))
st.iframe(f"https://sketchfab.com/models/{MODELS[choice]}/embed", height=500)
st.caption("3D models by Z-Anatomy on Sketchfab (CC BY-SA), based on BodyParts3D.")

st.caption("Source: [Wikipedia](https://en.wikipedia.org), text under CC BY-SA. "
           "For study only, not medical advice.")
