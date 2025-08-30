from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from backend.agents import parse_job, parse_resume, reparse_resume, ats_score
from backend.utils import extract_text_from_pdf, scrape_job_url, build_resume

app=FastAPI(title="Resume builder AI", version="1.0")

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")

# Serve static files (CSS, JS)
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/")
async def serve_ui():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True, 
    allow_methods=["*"],
    allow_headers=["*"],
)


app.post("/parse_job" )
async def parse_job_endpoint(url: str = Form(...)):
    """Scrape and parse the job description from a URL."""
    job_text= await scrape_job_url(url)
    job_info= await parse_job(job_text)
    return {"job_text": job_text, "job_info": job_info}



@app.post("/parse_resume")
async def parse_resume_endpoint(file: UploadFile):
    """Extract and parse the resume from a PDF file."""
    resume_text = await extract_text_from_pdf(file)
    resume_info = await parse_resume(resume_text)
    return{"resume_text": resume_text, "resume_info": resume_info}

@app.post("/generate_resume")
async def generate_resume_endpoint(
    file: UploadFile,
    job_url: str = Form(...)
    ):

    """Generate a tailored resume based on the job description and uploaded resume."""
    # Extract texts
    resume_text =  extract_text_from_pdf(file)
    job_text =  scrape_job_url(job_url)

    # Parse Job and Resume
    job_info =  parse_job(job_text)
    resume_info =  parse_resume(resume_text)

    #Reparse Resume with Job info
    rephrased_resume =  reparse_resume(resume_info, job_info) 

    #Build Resume PDF
    resume_file_path =  build_resume(rephrased_resume)

    # ATS Score
    score=  ats_score(rephrased_resume, job_text)


    return FileResponse(
        path=resume_file_path,
        filename="Tailored_Resume.pdf",
        media_type="application/pdf",
        headers={"X-ATS-Score": str(score)}  # optional: include ATS score in header
    )

@app.get("/")
async def root():
    return {"message": "Welcome to the Resume Builder AI API"}  