import streamlit as st
import requests

# Page Config
st.set_page_config(page_title="AI Resume Builder", layout="wide")

st.title("🚀 AI-Powered Resume & Portfolio Builder")
st.write("Generate a tailored resume in seconds using Generative AI.")

# Sidebar for API Key (Keep it secure)
api_token = st.sidebar.text_input("Enter Hugging Face Token", type="password")

# Input Form
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name")
        contact = st.text_area("Contact Info (Email, Phone, LinkedIn)")
        skills = st.text_area("Technical Skills (comma separated)")
    with col2:
        experience = st.text_area("Work/Project Experience")
        job_desc = st.text_area("Target Job Description")

if st.button("Generate Tailored Resume"):
    if not api_token:
        st.error("Please enter your Hugging Face Token in the sidebar!")
    else:
        # Using a Generative AI model from Hugging Face
        API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"
        headers = {"Authorization": f"Bearer {api_token}"}
        
        prompt = f"Write a professional resume for {name}. Contact: {contact}. Skills: {skills}. Experience: {experience}. Tailor it for this job: {job_desc}. Use professional bullet points."
        
        response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
        
        if response.status_code == 200:
            result = response.json()[0]['generated_text']
            st.success("Resume Generated!")
            st.markdown("### Your Polished Resume")
            st.write(result)
        else:
            st.error("AI Generation failed. Check your token.")
