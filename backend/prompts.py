from langchain.prompts import PromptTemplate

# --- Job Parser Prompt ---
job_parser_prompt = PromptTemplate(
    input_variables=["job_text"],
    template="""
    You are an expert HR assistant.
    Extract key skills, responsibilities, and requirements 
    from the following job description.

    Return output as JSON with fields:
    - skills
    - responsibilities
    - qualifications

    Job Description:
    {job_text}
    """
)

# --- Resume Parser Prompt ---
resume_parser_prompt = PromptTemplate(
    input_variables=["resume_text"],
    template="""
    You are a resume parser.
    Extract structured details from this resume text. 

    Return as JSON with fields:
    - skills
    - work_experience
    - education
    - certifications

    Resume:
    {resume_text}
    """
)

# --- Rephrase Prompt ---
rephrase_prompt = PromptTemplate(
    input_variables=["resume_section", "job_keywords"],
    template="""
    You are a career assistant.
    Rephrase the following resume section so that it 
    better matches the given job keywords. 

    Do NOT invent new skills or technologies.  
    Only rephrase wording or use synonyms.  
    Keep the meaning intact.

    Job Keywords: {job_keywords}

    Resume Section:
    {resume_section}
    """
)

