import boto3
import os
import time

# Dummy credentials for LocalStack
os.environ['AWS_ACCESS_KEY_ID'] = 'test'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'test'
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'

sqs = boto3.client(
    'sqs',
    endpoint_url='http://localstack:4566',
    region_name='us-east-1'
)

INPUT_QUEUE = 'bridge-queue'
PROCESSED_QUEUE = 'processed-queue'
DLQ_QUEUE = 'dlq-queue'


def get_or_create_queue(name):
    try:
        return sqs.get_queue_url(QueueName=name)['QueueUrl']
    except sqs.exceptions.QueueDoesNotExist:
        print(f"{name} not found. Creating it...")
        sqs.create_queue(QueueName=name)
        return sqs.get_queue_url(QueueName=name)['QueueUrl']


# Get all queue URLs
input_url = get_or_create_queue(INPUT_QUEUE)
processed_url = get_or_create_queue(PROCESSED_QUEUE)
dlq_url = get_or_create_queue(DLQ_QUEUE)

print("Processor running with DLQ enabled")

while True:
    response = sqs.receive_message(
        QueueUrl=input_url,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=10
    )

    messages = response.get("Messages", [])

    if not messages:
        print("No messages...")
        continue

    for msg in messages:
        try:
            body = msg["Body"]
            print("Processing:", body)

            # 🔴 Simulated failure condition
            if "fail" in body.lower():
                raise Exception("Simulated processing failure")

            # ✅ Success path
            processed_body = body + " | processed=true"

            sqs.send_message(
                QueueUrl=processed_url,
                MessageBody=processed_body
            )

            print("Sent to processed-queue")

        except Exception as e:
            # ❌ Failure path → DLQ
            print("Error:", str(e))

            sqs.send_message(
                QueueUrl=dlq_url,
                MessageBody=msg["Body"]
            )

            print("Sent to DLQ")

        finally:
            # Always delete original message
            sqs.delete_message(
                QueueUrl=input_url,
                ReceiptHandle=msg["ReceiptHandle"]
            )
