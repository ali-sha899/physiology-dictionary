import streamlit as st

from physiology_dictionary import get_definition

st.title("Physiology Dictionary")

term = st.text_input("Enter a physiology term").strip()
if term:
    with st.spinner("Searching..."):
        st.write(get_definition(term))

st.caption("Source: [Wikipedia](https://en.wikipedia.org), text under CC BY-SA. "
           "For study only, not medical advice.")
