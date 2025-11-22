import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from docx import Document
from io import BytesIO
import base64

load_dotenv()

def generate_docx(result):
    doc = Document()
    doc.add_heading('Healthcare Diagnosis and Treatment Recommendations', 0)
    doc.add_paragraph(result)
    bio = BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio

def get_download_link(bio, filename):
    b64 = base64.b64encode(bio.read()).decode()
    return f'<a href="data:application/vnd.openxmlformats-officedocument.wordprocessingml.document;base64,{b64}" download="{filename}">Download Diagnosis and Treatment Plan</a>'

st.set_page_config(layout="wide")
st.title("Doctor Assist AI - Groq Powered")

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.1
)

# Input fields
gender = st.selectbox('Select Gender', ('Male', 'Female', 'Other'))
age = st.number_input('Enter Age', min_value=0, max_value=120, value=25)
symptoms = st.text_area('Enter Symptoms', 'e.g., fever, cough, headache')
medical_history = st.text_area('Enter Medical History', 'e.g., diabetes, hypertension')

if st.button("Get Diagnosis and Treatment Plan"):
    with st.spinner('Generating recommendations...'):
        # Create diagnosis prompt
        diagnosis_prompt = f"""
        You are an expert medical diagnostician. Analyze the following patient information and provide a preliminary diagnosis.
        
        Patient Information:
        - Gender: {gender}
        - Age: {age}
        - Symptoms: {symptoms}
        - Medical History: {medical_history}
        
        Please provide:
        1. A preliminary diagnosis with the most likely conditions
        2. Brief explanation of your reasoning
        3. Recommended next steps for confirmation
        
        Keep your response professional and informative.
        """
        
        # Get diagnosis
        diagnosis_messages = [
            SystemMessage(content="You are an expert medical diagnostician with extensive knowledge of medical conditions."),
            HumanMessage(content=diagnosis_prompt)
        ]
        
        diagnosis_result = llm.invoke(diagnosis_messages)
        
        # Create treatment prompt
        treatment_prompt = f"""
        Based on the following diagnosis and patient information, provide a comprehensive treatment plan.
        
        Patient Information:
        - Gender: {gender}
        - Age: {age}
        - Symptoms: {symptoms}
        - Medical History: {medical_history}
        
        Diagnosis: {diagnosis_result.content}
        
        Please provide:
        1. Detailed treatment recommendations
        2. Medications (if applicable)
        3. Lifestyle modifications
        4. Follow-up care instructions
        5. Warning signs to watch for
        
        Keep recommendations practical and safe.
        """
        
        # Get treatment plan
        treatment_messages = [
            SystemMessage(content="You are a medical treatment specialist who creates comprehensive treatment plans."),
            HumanMessage(content=treatment_prompt)
        ]
        
        treatment_result = llm.invoke(treatment_messages)
        
        # Combine results
        final_result = f"""
PRELIMINARY DIAGNOSIS:
{diagnosis_result.content}

TREATMENT PLAN:
{treatment_result.content}

DISCLAIMER: This is an AI-generated preliminary assessment. Please consult with a qualified healthcare professional for proper medical diagnosis and treatment.
        """
        
        st.write("## Medical Assessment Results")
        st.write(final_result)
        
        # Generate downloadable document
        docx_file = generate_docx(final_result)
        download_link = get_download_link(docx_file, "medical_assessment.docx")
        st.markdown(download_link, unsafe_allow_html=True)