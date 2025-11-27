from fastapi import FastAPI
from typing import Dict, List

app = FastAPI()

wells_list = [
    {"id": "w1", "name": "w1", "active": True},
    {"id": "w2", "name": "w2", "active": True},
    {"id": "w3", "name": "w3", "active": False},
    {"id": "w4", "name": "w4", "active": True},
    {"id": "w5", "name": "w5", "active": True},
    {"id": "w6", "name": "w6", "active": False}
]

@app.get("/")
def root():
    return {"message": "Wells API is live. Visit /wells"}

@app.get("/wells")
def get_wells() -> Dict[str, List[Dict]]:
    return {"items": wells_list}
