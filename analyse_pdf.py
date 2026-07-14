from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client()  # reads GEMINI_API_KEY from env automatically

def analyse_resume(resume_content, job_description):
    prompt = f"""
    You are a professional resume analyser.
    
    Resume:
    {resume_content}

    Jobe description:
    {job_description}

    Task:
    - Analyse the resume against the job description
    - Give a match score out of 100.
    - Highlight missing skills or expression.
    - Suggest improvements.

    Return the result in structured format:
    Match Score: XX/100
    Missing Skills:

    - ...
    Seggustions:
    - ...
    Summary:

    ...
    
    """

    chat_response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
    )

    return chat_response.text
