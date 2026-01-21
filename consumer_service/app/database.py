from sqlalchemy import create_engine, Column, String, DateTime, UniqueConstraint
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import uuid

import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:password@localhost:5432/events_db"
)

Base = declarative_base()


class UserActivity(Base):
    __tablename__ = "user_activities"

    __table_args__ = (
        UniqueConstraint("user_id", "action", "timestamp", name="unique_event"),
    )

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, nullable=False)
    action = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    processed_at = Column(DateTime, default=datetime.utcnow)



engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(engine)


from sqlalchemy.exc import IntegrityError

def save_user_activity(payload):
    session = SessionLocal()

    try:
        activity = UserActivity(
            user_id=payload["user_id"],
            action=payload["action"],
            timestamp=datetime.fromisoformat(payload["timestamp"])
        )
        session.add(activity)
        session.commit()
        print("Inserted new event")

    except IntegrityError:
        # Duplicate is EXPECTED, not an error
        session.rollback()
        print("Duplicate event ignored")
        return  # <<< IMPORTANT: stop here cleanly

    finally:
        session.close()
