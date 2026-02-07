from fastapi import FastAPI
from app.tasks import send_email


app= FastAPI()

@app.post("/send-email/")
def send_email_api(email:str):
    task=send_email.delay(email)
    return{
        "message":"email queued",
        "task_id":task.id,
    }


# 👉 What .delay() does:
# Sends a message to RabbitMQ.
# RabbitMQ stores the job.
# Celery worker picks it up.
# Worker runs the function in background.
# So FastAPI does NOT wait for the email to finish.
# return {
#     "message": "email queued",
#     "task_id": task.id,
# }
# API immediately responds:
# ✔ Job queued
# ✔ Returns unique task ID