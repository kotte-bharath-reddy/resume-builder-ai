import os
from dotenv import load_dotenv
from langchain.chains import LLMChain
from langchain_huggingface import HuggingFaceEndpoint
from backend.prompts import job_parser_prompt, resume_parser_prompt, rephrase_prompt
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()
hr_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# Initialize LLM BLOOMZ from Hugging Face Hub
llm = HuggingFaceEndpoint(
    endpoint_url="https://api-inference.huggingface.co/models/bigscience/test-bloomd-6b3",
    huggingfacehub_api_token=hr_token,
    temperature=0.3,          # directly pass parameters
    max_new_tokens=512
)

# LangChain Chains (Agents)
job_parser_chain = LLMChain(llm=llm, prompt=job_parser_prompt)
resume_parser_chain = LLMChain(llm=llm, prompt=resume_parser_prompt)
rephrase_chain = LLMChain(llm=llm, prompt=rephrase_prompt)

# Function to wrap the chains
def parse_job(job_text: str):
    """Parse job description text to extract key details."""
    return job_parser_chain.invoke({"job_text": job_text})

def parse_resume(resume_text: str):
    """Parse resume text to extract structured details."""
    return resume_parser_chain.invoke({"resume_text": resume_text})

def reparse_resume(resume_section: str, job_keywords: str):
    """Rephrase resume section to better match job keywords."""
    return rephrase_chain.invoke({
        "resume_section": resume_section,
        "job_keywords": job_keywords
    })

# ATS Agent
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

def ats_score(resume_text: str, job_text: str):
    """Compute the ATS score based on the cosine similarity of the resume."""
    emb_resume = embeddings.embed_documents([resume_text])
    emb_job = embeddings.embed_documents([job_text])

    # Cosine similarity
    score = sum(a*b for a, b in zip(emb_resume[0], emb_job[0])) / (
        (sum(a*a for a in emb_resume[0]) ** 0.5) *
        (sum(b*b for b in emb_job[0]) ** 0.5)
    )
    return round(score * 100, 2)
