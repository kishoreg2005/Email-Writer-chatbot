import streamlit as st
import google.generativeai as genai
genai.configure(api_key="Api-Key")
model = genai.GenerativeModel("gemini-2.5-flash")
topic = st.text_input("Email Topic")
if st.button("Generate"):
    prompt = "Write a professional email about " + topic
    response = model.generate_content(prompt)
    st.write(response.text)