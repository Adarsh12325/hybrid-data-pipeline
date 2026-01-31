import boto3
import os
import time
from google.cloud import pubsub_v1

# -------------------------
# Load config from ENV
# -------------------------
QUEUE_NAME = os.environ["SQS_QUEUE_NAME"]
LOCALSTACK_ENDPOINT = os.environ["LOCALSTACK_ENDPOINT"]
PROJECT_ID = os.environ["GCP_PROJECT_ID"]
TOPIC_ID = os.environ["PUBSUB_TOPIC"]

# -------------------------
# AWS / LocalStack SQS
# -------------------------
sqs = boto3.client(
    "sqs",
    endpoint_url=LOCALSTACK_ENDPOINT,
    region_name=os.environ["AWS_DEFAULT_REGION"]
)

# -------------------------
# GCP Pub/Sub
# -------------------------
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

# -------------------------
# Wait for SQS queue
# -------------------------
while True:
    try:
        response = sqs.get_queue_url(QueueName=QUEUE_NAME)
        queue_url = response['QueueUrl']
        break
    except sqs.exceptions.QueueDoesNotExist:
        print(f"Queue {QUEUE_NAME} not found, creating...")
        sqs.create_queue(QueueName=QUEUE_NAME)
        time.sleep(2)

print(f"Queue ready at {queue_url}")
print("Bridge started. Polling SQS...")

# -------------------------
# Main loop with exponential backoff
# -------------------------
backoff = 1  # start with 1 second

while True:
    try:
        response = sqs.receive_message(
            QueueUrl=queue_url,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=10
        )

        messages = response.get("Messages", [])

        if not messages:
            # No messages, apply backoff
            print(f"No messages, waiting {backoff}s...")
            time.sleep(backoff)
            backoff = min(backoff * 2, 30)  # max 30s
            continue
        else:
            # Reset backoff when a message is found
            backoff = 1

        for msg in messages:
            body = msg["Body"]
            receipt = msg["ReceiptHandle"]

            try:
                print("Received from SQS:", body)

                # Publish to Pub/Sub
                publisher.publish(topic_path, body.encode("utf-8")).result()
                print("Published to Pub/Sub")

                # Delete message from SQS after success
                sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=receipt)
                print("Deleted from SQS")

            except Exception as e:
                print("ERROR publishing to Pub/Sub:", e)
                # Keep the message in SQS for retry

    except Exception as e:
        print("ERROR polling SQS:", e)
        # Wait a bit before retrying in case of connection issues
        time.sleep(5)
