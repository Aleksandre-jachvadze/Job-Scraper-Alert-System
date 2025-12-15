from apscheduler.schedulers.blocking import BlockingScheduler
from scraper import scrape_jobs
from notifier import send_email, send_telegram
from models import db, Job
from app import app
from config import KEYWORDS

def job_task():
    jobs = scrape_jobs()
    filtered = [j for j in jobs if any(k.lower() in j['title'].lower() for k in KEYWORDS)]

    with app.app_context():
        new_jobs = []
        for j in filtered:
            exists = Job.query.filter_by(link=j['link']).first()
            if not exists:
                job = Job(title=j['title'], company=j['company'], link=j['link'])
                db.session.add(job)
                new_jobs.append(j)
        db.session.commit()

        if new_jobs:
            send_email(new_jobs)
            send_telegram(new_jobs)

scheduler = BlockingScheduler()
scheduler.add_job(job_task, 'interval', hours=24)
scheduler.start()
