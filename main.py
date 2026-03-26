from celery.result import AsyncResult
from fastapi import FastAPI

from worker import predict_task

app = FastAPI()

@app.post("/predict")
async def run_prediction():
    # On envoie la tâche au broker sans attendre
    job = predict_task.delay()
    return {"task_id": job.id}

@app.get("/status/{task_id}")
async def get_status(task_id):
    res = AsyncResult(task_id)
    return {
        "task_id": task_id,
        "status": res.status, 
        "result": res.result if res.ready() else None,
    }