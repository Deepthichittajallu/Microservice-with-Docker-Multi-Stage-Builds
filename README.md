# Microservice with Docker Multi-Stage Builds

## 📌 Overview
This project demonstrates a **production-grade event-driven microservice architecture** using **FastAPI, RabbitMQ, PostgreSQL, and Docker**.

The system is designed to:
- Accept events via an HTTP API
- Publish events to a message queue (RabbitMQ)
- Consume events asynchronously
- Persist events into a PostgreSQL database
- Ensure **idempotency** (duplicate events are ignored)
- Run the entire system using **Docker Compose**

---

## 🏗️ Architecture

```
Client
  |
  v
FastAPI Producer  --->  RabbitMQ Queue  --->  Consumer Service  ---> PostgreSQL
```

### Components
- **Producer Service**: FastAPI-based REST API
- **RabbitMQ**: Message broker
- **Consumer Service**: Background worker processing messages
- **PostgreSQL**: Persistent storage
- **Docker Compose**: Orchestration
- **Multi-stage Docker builds**: Optimized container images

---

## ⚙️ Tech Stack
- Python 3.11
- FastAPI
- RabbitMQ
- PostgreSQL
- SQLAlchemy
- Docker & Docker Compose

---

## 🚀 How to Run the Project

### Prerequisites
- Docker Desktop installed and running

### Start Everything
From the **project root directory**, run:

```bash
docker-compose up --build
```

This command:
- Builds producer & consumer images
- Starts RabbitMQ, PostgreSQL, Producer, and Consumer
- Connects all services automatically

---

## 🔍 Access Services

### Producer API (Swagger UI)
```
http://localhost:8000/docs
```

### RabbitMQ Management UI
```
http://localhost:15672
```
**Username:** guest  
**Password:** guest

---

## 📤 Sample API Request

**POST** `/api/events`

```json
{
  "type": "USER_ACTIVITY",
  "payload": {
    "user_id": "d7d02511-b0e2-416d-8889-4b6d5a5f3c11",
    "action": "login",
    "timestamp": "2024-01-01T10:00:00"
  }
}
```

### Expected Behavior
- API returns **202 Accepted**
- Event is published to RabbitMQ
- Consumer processes the event
- Event is saved to PostgreSQL
- Duplicate events are **ignored safely**

---

## 🔐 Idempotency Handling

To avoid duplicate data:
- A **unique constraint** is applied on  
  `(user_id, action, timestamp)`
- Duplicate events are detected and ignored
- Consumer remains crash-safe

---

## 🧪 Verify Database Data

```bash
docker exec -it microservice-with-docker-multi-stage-builds-db-1 psql -U user -d events_db
```

```sql
SELECT * FROM user_activities;
```

---

## 📦 Project Structure

```
.
├── docker-compose.yml
├── producer_service
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app
│       ├── main.py
│       ├── models.py
│       └── event_publisher.py
├── consumer_service
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app
│       ├── main.py
│       ├── event_consumer.py
│       └── database.py
└── README.md
```

---

## 🏁 Conclusion

This project demonstrates:
- Asynchronous processing
- Message-based communication
- Fault tolerance
- Idempotency
- Clean containerization using Docker

It follows **real-world backend engineering best practices** and is suitable for learning, interviews, and production-grade system design.

---

✨ **Built with care and clarity**
