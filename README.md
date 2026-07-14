AI Resume Analyser
A Python tool that reads a resume PDF, compares it against a job description, and returns a structured analysis, a match score out of 100, missing skills, and concrete suggestions for improvement.
How it works

Extracts raw text from a PDF resume using PyMuPDF (fitz)
Sends the resume text and job description to Google's Gemini API
Returns a structured breakdown: match score, missing skills, suggestions, and a summary

Tech stack

Python
PyMuPDF for PDF text extraction
Google Gemini API (google-genai) for analysis
python-dotenv for environment config

Setup

Clone the repo and create a virtual environment
pip install -r requirements.txt
Add your Gemini API key to a .env file:
GEMINI_API_KEY=your_key_here

Run python main.py

Why I built this
Practicing backend Python development and working with LLM APIs this project combines PDF parsing, prompt engineering, and structured AI output into a practical tool.