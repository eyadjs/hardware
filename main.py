from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

latest = {}

class SensorData(BaseModel):
    temperature: float
    humidity: float
    pressure: float

@app.post("/data")
def receive_data(data: SensorData):
    global latest
    latest = {
        "temperature": data.temperature,
        "humidity": data.humidity,
        "pressure": data.pressure,
        "timestamp": datetime.utcnow().isoformat()
    }
    return {"status": "ok"}

@app.get("/data")
def get_data():
    if not latest:
        return {"error": "No data yet"}
    return latest