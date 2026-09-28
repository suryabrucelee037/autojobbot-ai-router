from jobspy import scrape_jobs
import pandas as pd

def fetch_jobs():
    queries = ["Java Developer", "Backend Developer", "Software Engineer"]
    search_query = " OR ".join(queries)
    
    # 1. Fetch Remote Jobs (LinkedIn, Indeed, Google)
    remote_jobs = scrape_jobs(
        site_name=["linkedin", "indeed", "google"],
        search_term=search_query,
        google_search_term=f"{search_query} remote",
        location="Remote",
        results_wanted=25,
        hours_old=72,
        is_remote=True,
        linkedin_fetch_description=True,
        description_format="markdown"
    )
    
    # 2. Fetch Hybrid Jobs (Hyderabad, India)
    hybrid_jobs = scrape_jobs(
        site_name=["linkedin", "indeed", "google"],
        search_term=search_query,
        google_search_term=f"{search_query} jobs in Hyderabad hybrid",
        location="Hyderabad, Telangana, India",
        country_indeed="india",
        results_wanted=20,
        hours_old=72,
        linkedin_fetch_description=True,
        description_format="markdown"
    )
    
    # Combine and drop duplicate URLs
    all_jobs = pd.concat([remote_jobs, hybrid_jobs]).drop_duplicates(subset=['job_url'])
    return all_jobs.to_dict('records')
