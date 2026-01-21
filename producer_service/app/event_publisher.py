import pika
import os


def publish_event(queue_name: str, message: str):
    # Read RabbitMQ URL from environment variable
    amqp_url = os.getenv("AMQP_URL", "amqp://guest:guest@localhost:5672/")

    # Connect to RabbitMQ
    connection = pika.BlockingConnection(pika.URLParameters(amqp_url))
    channel = connection.channel()

    # Declare queue (creates if not exists)
    channel.queue_declare(queue=queue_name, durable=True)

    # Publish message
    channel.basic_publish(
        exchange="",
        routing_key=queue_name,
        body=message
    )

    # Close connection
    connection.close()
