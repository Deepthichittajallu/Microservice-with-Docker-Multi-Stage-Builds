from pydantic import BaseModel, Field
from datetime import datetime
import uuid
from typing import Literal


# This describes the payload part
class EventPayload(BaseModel):
    user_id: uuid.UUID
    action: str = Field(
        ...,
        pattern="^(login|logout|view_product|add_to_cart|checkout)$"
    )
    timestamp: datetime


# This describes the full event
class UserActivityEvent(BaseModel):
    type: Literal["USER_ACTIVITY"]
    payload: EventPayload
