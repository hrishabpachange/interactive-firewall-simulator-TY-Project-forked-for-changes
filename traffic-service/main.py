from fastapi import FastAPI
from models import TrafficPacket

app = FastAPI(title="Traffic Service")

@app.post("/traffic")
def generate_traffic(packet: TrafficPacket):
    return {
        "message": "Traffic packet generated",
        "packet": packet
    }
