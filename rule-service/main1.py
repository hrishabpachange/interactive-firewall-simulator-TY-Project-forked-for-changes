from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from models import FirewallRule
from storage import RULES_DB
import os

app = FastAPI(title="Rule Service")

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the HTML file
@app.get("/")
def serve_frontend():
    html_path = os.path.join(os.path.dirname(__file__), "firewall.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {"message": "Place firewall.html in the rule-service directory"}

# POST Request - Add Rule
@app.post("/rules")
def add_rule(rule: FirewallRule):
    # Check if rule with same ID exists and update it
    for i, existing_rule in enumerate(RULES_DB):
        if existing_rule.id == rule.id:
            RULES_DB[i] = rule
            RULES_DB.sort(key=lambda r: r.priority)
            return {"message": "Rule updated", "rule": rule}
    
    # Add new rule
    RULES_DB.append(rule)
    RULES_DB.sort(key=lambda r: r.priority)
    return {"message": "Rule added", "rule": rule}

# GET Request - Get All Rules
@app.get("/rules")
def get_rules():
    return RULES_DB

# DELETE Request - Delete Rule
@app.delete("/rules/{rule_id}")
def delete_rule(rule_id: int):
    for rule in RULES_DB:
        if rule.id == rule_id:
            RULES_DB.remove(rule)
            return {"message": "Rule deleted"}
    raise HTTPException(status_code=404, detail="Rule not found")

# Clear all rules
@app.delete("/rules")
def clear_rules():
    RULES_DB.clear()
    return {"message": "All rules cleared"}