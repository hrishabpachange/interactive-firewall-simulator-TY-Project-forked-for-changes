# 🔐 Interactive Firewall Simulator

**FastAPI · Pydantic · Microservices**

An **educational firewall simulation platform** built using **FastAPI microservices** that allows users to define firewall rules, simulate network traffic, and observe how packets are allowed or blocked based on real firewall logic such as **CIDR subnet matching**, **protocol filtering**, and **rule priority evaluation**.

This project is designed to help understand **how firewalls work internally** by visualizing rule matching and decision-making.

---

## 📌 Features

- Microservices-based architecture
- Firewall rule creation and management
- CIDR / subnet-based IP matching
- Priority-based rule evaluation (first match wins)
- Traffic packet simulation
- Detailed rule evaluation logs
- RESTful APIs with OpenAPI documentation
- Pydantic-based request validation

---

## 🧱 System Architecture
```
Interactive-Firewall-Simulator/
│
├── rule-service/ # Firewall rule management
├── traffic-service/ # Traffic packet generator
├── engine-service/ # Firewall simulation engine
│
└── README.md
```
### Microservices Overview

| Service         | Responsibility                     | Port |
| --------------- | ---------------------------------- | ---- |
| Rule Service    | Add / view / delete firewall rules | 8001 |
| Traffic Service | Generate traffic packets           | 8002 |
| Engine Service  | Evaluate traffic against rules     | 8003 |

---

## 🛠️ Tech Stack

- **Backend Framework:** FastAPI
- **Data Validation:** Pydantic
- **Language:** Python
- **Architecture:** Microservices
- **API Testing:** Postman / Swagger UI
- **IP Matching:** Python `ipaddress` module

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- pip

---

### Install Dependencies

Install all required runtime and development dependencies using the root-level requirements file:

```bash
pip install -r requirements_dev.txt
```
---

### Installation

Make sure Python 3.9 or higher is installed.

Install FastAPI and Uvicorn using pip:

```bash
pip install fastapi uvicorn
```

---

## ▶ Running the Services

### 1️⃣ Rule Service

```bash
cd rule-service
pip install -r requirements.txt
uvicorn main:app --port 8001 --reload
```

2️⃣ Traffic Service

```bash
cd traffic-service
pip install -r requirements.txt
uvicorn main:app --port 8002 --reload
```

3️⃣ Firewall Engine Service

```bash
cd engine-service
pip install -r requirements.txt
uvicorn main:app --port 8003 --reload
```

🧪 API Testing
🔹 Add Firewall Rule
POST `http://localhost:8001/rules`

```json
{
  "id": 1,
  "priority": 1,
  "source_ip": "192.168.1.0/24",
  "destination_ip": "Any",
  "port": "80",
  "protocol": "TCP",
  "action": "allow"
}
```

🔹 Simulate Traffic
POST `http://localhost:8003/simulate`

```json
{
  "source_ip": "192.168.1.15",
  "destination_ip": "10.0.0.5",
  "port": 80,
  "protocol": "TCP",
  "time": "17:30"
}
```

✅ Response

```json
{
  "result": "ALLOW",
  "matched_rule": 1,
  "logs": ["Matched Rule #1 → ALLOW"]
}
```

🔍 Firewall Evaluation Logic

- Rules are evaluated in priority order

- First matching rule decides the action

Supports:

- CIDR subnet matching

- Protocol validation

- Port validation

- Default policy: DENY

📖 API Documentation (Swagger)

FastAPI auto-generated docs:

Rule Service:
http://localhost:8001/docs

Traffic Service:
http://localhost:8002/docs

Engine Service:
http://localhost:8003/docs

🎓 Learning Outcomes

- Understanding firewall internals

- Real-world packet filtering logic

- Microservices communication

- API-first backend design

- Secure default-deny policy

🔮 Future Enhancements

- Time-based rule enforcement

- Port range support

- Rule conflict detection

- Docker & docker-compose setup

- Frontend visualization (React / Vue)

- Persistent storage (PostgreSQL / Redis)

## 👨‍💻 Author

**Hrishab Pachange**  
AI/ML Engineer Intern at **Plainsurf Solutions**  
Backend Developer at **Innovate Dynamic**

