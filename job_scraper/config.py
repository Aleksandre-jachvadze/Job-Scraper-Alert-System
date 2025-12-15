import os

# DB
SQLALCHEMY_DATABASE_URI = 'sqlite:///jobs.db'

# Email
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

# Telegram
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Scraper Filters
KEYWORDS = ["frontend", "react", "javascript"]
LOCATION = "remote"
