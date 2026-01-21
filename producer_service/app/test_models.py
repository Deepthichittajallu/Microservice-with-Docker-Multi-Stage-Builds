from models import UserActivityEvent

data = {
    "type": "USER_ACTIVITY",
    "payload": {
        "user_id": "d7d02511-b0e2-416d-8889-4b6d5a5f3c11",
        "action": "login",
        "timestamp": "2024-01-01T10:00:00"
    }
}

event = UserActivityEvent(**data)
print("VALID EVENT:", event)