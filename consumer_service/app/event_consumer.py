import pika
import os
import json
from database import init_db, save_user_activity


def start_consumer():
    # Create table if not exists
    init_db()

    amqp_url = os.getenv("AMQP_URL", "amqp://guest:guest@localhost:5672/")
    connection = pika.BlockingConnection(pika.URLParameters(amqp_url))
    channel = connection.channel()

    channel.queue_declare(queue="user_activities_queue", durable=True)

    print("Waiting for messages... Press CTRL+C to stop.")

    def callback(ch, method, properties, body):
        try:
            data = json.loads(body.decode())
            payload = data["payload"]

            save_user_activity(payload)

        except Exception as e:
            # IMPORTANT: consumer must never crash
            print("Unexpected error:", e)

        finally:
            # ALWAYS acknowledge message (even duplicates)
            ch.basic_ack(delivery_tag=method.delivery_tag)


    channel.basic_consume(
        queue="user_activities_queue",
        on_message_callback=callback
    )

    channel.start_consuming()