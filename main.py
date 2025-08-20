import requests
from bs4 import BeautifulSoup
import smtplib
import os
from dotenv import load_dotenv

# Load credentials from .env file
load_dotenv()
EMAIL = os.getenv("email")
PASSWORD = os.getenv("password")
TO_EMAIL = os.getenv("to_email")

# Step 1: Scrape jobs
url = "https://remoteok.com/remote-python-jobs"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

jobs = []
for job in soup.find_all("tr", class_="job"):
    title = job.find("h2").get_text(strip=True) if job.find("h2") else "N/A"
    company = job.find("h3").get_text(strip=True) if job.find("h3") else "N/A"
    link = "https://remoteok.com" + job["data-href"] if job.has_attr("data-href") else "#"
    
    if any(keyword in title.lower() for keyword in ["python", "intern", "remote"]):
        jobs.append(f"{title} @ {company}\n{link}\n")

# Step 2: Send email
if jobs:
    message = "Subject: Job Alerts - Python/Intern/Remote\n\n" + "\n".join(jobs)
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, TO_EMAIL, message.encode("utf-8"))
        print("✅ Email sent with job alerts!")
else:
    print("❌ No matching jobs found.")
