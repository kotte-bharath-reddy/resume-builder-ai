import requests
from bs4 import BeautifulSoup
import pdfplumber
from fpdf import FPDF
import tempfile, os
from jinja2 import Environment, FileSystemLoader
# from weasyprint import HTML 
#Templete setup
TEMPLETE_DIR = os.path.join(os.path.dirname(__file__), 'templates')
env = Environment(loader=FileSystemLoader(TEMPLETE_DIR))


def scrape_job_url(url:str) -> str:
    """Scrape job description text from a given URL."""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    text="".join([p.get_text() for p in soup.find_all('p')])
    return text


def extract_text_from_pdf(file) -> str:
    """Extract text from the PDF"""
    text=""
    with pdfplumber.open(file.file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text

def build_resume(resume_text: str) -> str:
    """
    Generate a PDF resume from text using FPDF.
    Returns path to the saved PDF file.
    """
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_font("Arial", size=12)

        # Add content
        pdf.multi_cell(0, 10, resume_text)

        # Save to a temporary file
        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, "Tailored_Resume.pdf")
        pdf.output(file_path)
        return file_path
    except Exception as e:
        print(f"Error generating PDF: {e}")
        return ""


