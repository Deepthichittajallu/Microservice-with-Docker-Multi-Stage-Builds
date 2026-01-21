from fastapi import FastAPI, status, HTTPException
from models import UserActivityEvent
from event_publisher import publish_event

app = FastAPI(title="Event Producer API")


@app.post("/api/events", status_code=status.HTTP_202_ACCEPTED)
async def publish_user_event(event: UserActivityEvent):
    try:
        publish_event(
            queue_name="user_activities_queue",
            message=event.model_dump_json()
        )
        return {"message": "Event accepted for processing"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))