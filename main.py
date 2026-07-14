import fitz
from dotenv import load_dotenv
from analyse_pdf import analyse_resume
import os

load_dotenv()


def extract_text_from_resume(path_pdf):
    doc = fitz.open(path_pdf)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def main():
    path_pdf = "Ebuka_Victor_CV.docx"

    if not os.path.exists(path_pdf):
        print(f"Error: could not find '{path_pdf}'. Check the file is in this folder.")
        return

    resume_content = extract_text_from_resume(path_pdf)

    job_description = """
    We are hiring a Python backend developer with experience in:
    - Flask or Django
    - REST API development
    - Postgresql or MySQL
    - Docker (optional)
    - AWS or cloud development (optional)
    """

    result = analyse_resume(resume_content, job_description)
    print("Resume Analysis")
    print(result)


if __name__ == "__main__":
    main()