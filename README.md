# Hybrid Cloud Data Pipeline (Up to Step 4)
## Project Overview
```
This project demonstrates a hybrid cloud data pipeline that connects a local AWS-like environment (LocalStack) with Google Cloud Pub/Sub using a Bridge application.
The system simulates real-world enterprise architectures where data flows between multiple cloud providers.
```
## Completed till: Step 4 – Bridge Application

### Architecture Overview
```
Producer
   ↓
LocalStack SQS (bridge-queue)
   ↓
Bridge Application (Docker)
   ↓
GCP Pub/Sub Topic
```


### Additionally:
```
Failed messages are routed to a Dead Letter Queue (DLQ)

All components run locally using Docker & Docker Compose
```

### Completed Steps Summary

- Step 1: Local AWS Environment using LocalStack
```
LocalStack container created using Docker

AWS SQS service enabled

Queues created:

bridge-queue (main queue)

processed-queue

dlq-queue

AWS CLI configured inside LocalStack

Verified message send and receive operations
```

- Step 2: Message Flow & DLQ Implementation
```
Normal messages:

Successfully processed and sent to processed-queue

Failure messages:

Automatically routed to dlq-queue

Verified behavior using AWS CLI commands
```

- Step 3: Docker & Environment Configuration
```
Docker and Docker Compose used to orchestrate services

.env file created for environment variables

Services defined:

LocalStack

Bridge Application

GCP service account key (key.json) mounted securely into container
```

- Step 4: Bridge Application (Core Component)
```
The Bridge Application connects LocalStack (AWS SQS) with GCP Pub/Sub.

 Bridge Logic ->

Continuously polls SQS (bridge-queue)

Receives messages from LocalStack

Extracts message payload

Publishes payload to GCP Pub/Sub topic

Deletes message from SQS to prevent reprocessing


 Technologies Used ->

Python

boto3 (AWS SDK)

google-cloud-pubsub

Docker


 Key Features ->

Reliable polling with long polling

Message deletion after successful publish

Uses environment variables for credentials


Fully containerized
```

### Project Structure
```
hybrid-project/
│
├── docker-compose.yml
├── .env
├── key.json
│
├── bridge/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── bridge.py
│
├── processor/
|   |--Dockerfile
|   |--requirements.txt 
|   |--main.py    # (need correction for Step 5)
│
└── README.md
```

### Environment Variables
```
Defined in .env file:
```
```
# GCP
GCP_PROJECT_ID=hybrid-project
GCP_REGION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=/app/key.json

#AWS
AWS_ACCESS_KEY_ID=test
AWS_SECRET_ACCESS_KEY=test
AWS_DEFAULT_REGION=us-east-1

#LocalStack
LOCALSTACK_ENDPOINT=http://localstack:4566
SQS_QUEUE_NAME=data-processing-queue
PUBSUB_TOPIC=localstack-events
```

### Testing Performed
```
Send Message to SQS
aws --endpoint-url=http://localhost:4566 sqs send-message \
  --queue-url http://localhost:4566/000000000000/bridge-queue \
  --message-body "test message"

Receive from Processed Queue
aws --endpoint-url=http://localhost:4566 sqs receive-message \
  --queue-url http://localhost:4566/000000000000/processed-queue

Receive from DLQ
aws --endpoint-url=http://localhost:4566 sqs receive-message \
  --queue-url http://localhost:4566/000000000000/dlq-queue
```

## Not Implemented Yet
```
GCP Cloud Function

GCP Cloud SQL

DynamoDB write-back from GCP

These belong to Step 5 and require GCP billing, so they are excluded.
```

### Current Task Completion Status
```
Step	                 Status
LocalStack Setup	     Completed
SQS + DLQ	             Completed
Docker Setup           Completed
Bridge Application	   Completed
GCP Cloud Function	   Not Started

Overall Completion: ~60–65%
```

### Conclusion
```
This project successfully demonstrates:

Local AWS service simulation

Reliable message handling with DLQ

Cross-cloud integration design

Real-world hybrid cloud architecture

The remaining steps can be completed later or simulated locally.
```
