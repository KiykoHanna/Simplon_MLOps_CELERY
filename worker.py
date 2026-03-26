import os
import time
from dotenv import load_dotenv

from celery import Celery

load_dotenv()

#  Configuration dynamique via Docker Compose (avec défaut)
BROKER_URL = os.getenv("CELERY_BROKER_URL", "amqp://guest:guest@rabbitmq:5672//")
RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")

app = Celery("ml_tasks", 
broker=BROKER_URL, 
backend=RESULT_BACKEND)

@app.task(name="predict_task")
def predict_task():
    # Simulation d'un modèle d'IA lourd
    processing_time = int(os.getenv("MODEL_LATENCY", "5"))
    time.sleep(processing_time)
    return {"status": "complete", "prediction": 42} 


