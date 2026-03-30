# Cloud Run Deployment Lab 🚀

## Overview
This project demonstrates deploying a containerized Flask application using Google Cloud Run. The application is built using Python, containerized with Docker, and deployed to a serverless environment with automatic scaling.

---

## Application Features
- Root endpoint (`/`) – returns a welcome message  
- Time endpoint (`/time`) – returns current server time  
- Health endpoint (`/health`) – returns service status  

---

## Tech Stack
- Python (Flask)
- Docker
- Google Cloud Run
- Google Container Registry

---

## Project Structure
cloud-run-lab/
│── app.py
│── Dockerfile
│── README.md

---

## Application Code (app.py)

from flask import Flask
import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Cloud Run App by Pranavi 🚀"

@app.route('/time')
def time():
    return f"Current server time: {datetime.datetime.now()}"

@app.route('/health')
def health():
    return {"status": "running"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

---

## Dockerfile

FROM python:3.10-slim

WORKDIR /app
COPY . /app

RUN pip install flask

EXPOSE 8080

CMD ["python", "app.py"]

---

## Deployment Steps

### Build and Push Docker Image
docker buildx build --platform linux/amd64 \
  -t gcr.io/mlopslab5-491503/cloud-run-app \
  --push .

### Deploy to Cloud Run
gcloud run deploy cloud-run-app \
  --image gcr.io/mlopslab5-491503/cloud-run-app \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated

---

## Live Application
https://cloud-run-app-350234557941.us-central1.run.app

---

## Screenshots
(Add your screenshots here)

---

## Key Learnings
- Containerizing applications using Docker  
- Deploying serverless services on Google Cloud Run  
- Handling cross-platform (ARM vs AMD64) container issues  
- Managing authentication and permissions in GCP  

---

## Conclusion
This project demonstrates how to deploy scalable applications using Cloud Run, enabling automatic scaling and efficient resource usage without managing infrastructure.
