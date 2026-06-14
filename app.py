import streamlit as st
import requests

st.title("My Local AI")

prompt = st.text_input("Ask")

if st.button("Run"):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    st.write(response.json()["response"])