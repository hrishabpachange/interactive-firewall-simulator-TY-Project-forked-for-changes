from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from models import TrafficPacket, FirewallRule
from evaluator import evaluate_packet

RULE_SERVICE_URL = "http://localhost:8001/rules"

app = FastAPI(title="Firewall Engine Service")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/simulate")
def simulate(packet: TrafficPacket):
    try:
        rules_response = requests.get(RULE_SERVICE_URL, timeout=5)
        rules_data = rules_response.json()
        rules = [FirewallRule(**r) for r in rules_data]
        
        result = evaluate_packet(packet, rules)
        return result
    except requests.exceptions.RequestException as e:
        return {
            "result": "ERROR",
            "matched_rule": None,
            "logs": [f"Failed to connect to rule service: {str(e)}"]
        }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "engine"}