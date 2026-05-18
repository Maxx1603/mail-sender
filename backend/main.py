from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

WEBHOOK_URL = "https://manish217.app.n8n.cloud/webhook-test/send-resume"

class UserData(BaseModel):
    name: str
    email: str

@app.post("/send")
async def send_mail(data: UserData):

    payload = {
        "name": data.name,
        "email": data.email
    }

    requests.post(WEBHOOK_URL, json=payload)

    return {
        "message": "Mail request sent successfully"
    }