import time
from apscheduler.schedulers.blocking import BlockingScheduler
from fetcher import fetch_jobs
from matcher import evaluate_job
from applier import auto_apply
from notifier import send_update as send_telegram_update
from config import RESUME_PATH

APPLIED_JOBS = set()

def job_execution_cycle():
    print("=== Starting 3-hour job scan cycle ===")
    jobs = fetch_jobs()
    print(f"Scraped {len(jobs)} jobs. Evaluating safely with 6-second delays...")
    
    for job in jobs:
        job_url = job.get('job_url')
        if not job_url or job_url in APPLIED_JOBS:
            continue
            
        description = job.get('description', '')
        if not description:
            continue
            
        # STRICT 6-SECOND DELAY TO PREVENT 429 QUOTA ERRORS
        time.sleep(6)
        
        try:
            evaluation = evaluate_job(description)
            
            if evaluation.get('match_score', 0) >= 90 and evaluation.get('is_virtual_interview_supported', False):
                success = auto_apply(job_url, RESUME_PATH)
                
                if success:
                    APPLIED_JOBS.add(job_url)
                    send_telegram_update(
                        company=job.get('company', 'Unknown'),
                        role=job.get('title', 'Java Developer'),
                        score=evaluation['match_score'],
                        url=job_url
                    )
                    time.sleep(10)
        except Exception as e:
            print(f"Skipping {job.get('company', 'Unknown')} due to API limit: {e}")

if __name__ == "__main__":
    scheduler = BlockingScheduler(timezone="Asia/Kolkata")
    job_execution_cycle()
    scheduler.add_job(job_execution_cycle, 'interval', hours=3)
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        pass
