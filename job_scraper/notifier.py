import smtplib
import requests
from email.mime.text import MIMEText
from config import *

def send_email(jobs):
    if not EMAIL_USER:
        return

    body = "\n".join([f"{j['title']} - {j['company']}\n{j['link']}" for j in jobs])
    msg = MIMEText(body)
    msg['Subject'] = '🔥 New Job Alerts'
    msg['From'] = EMAIL_USER
    msg['To'] = EMAIL_USER

    with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)

def send_telegram(jobs):
    if not TELEGRAM_TOKEN:
        return

    text = "\n\n".join([f"{j['title']}\n{j['link']}" for j in jobs])
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": text})
