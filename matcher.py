import json
from google import genai
from google.genai import types
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

CANDIDATE_PROFILE = """
Name: Surya Maddimsetti
Role: Java Developer (4+ Years Exp)
Location: Andhra Pradesh / Hyderabad
Tech: Java 8/11/17, Spring Boot, Microservices, REST APIs, Hibernate, Angular 17+, Oracle SQL, PostgreSQL.
Must have: Remote or Hybrid (Hyderabad). Virtual interviews only.
"""

def evaluate_job(job_description: str) -> dict:
    prompt = f"""
    Evaluate this Job Description against the Candidate Profile. 
    Calculate a match_score (0-100).
    Verify if interviews can be virtual (assume true for remote jobs).
    
    Candidate Profile: {CANDIDATE_PROFILE}
    Job Description: {job_description}
    
    Return strict JSON: {{"match_score": int, "is_virtual_interview_supported": bool, "reason": "str"}}
    """
    
    response = client.models.generate_content(
        model='gemini-3.8-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        ),
    )
    return json.loads(response.text)
