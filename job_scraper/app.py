from flask import Flask, render_template
from config import SQLALCHEMY_DATABASE_URI
from models import db, Job
from scraper import scrape_jobs

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    jobs = Job.query.order_by(Job.id.desc()).all()
    return render_template("index.html", jobs=jobs)

if __name__ == '__main__':
    app.run(debug=True)
