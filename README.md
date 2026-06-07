# Kafka POC - Real-Time Order Processing System

## Overview

This project demonstrates the core concepts of Apache Kafka using a simple real-time order processing system.

The POC consists of:

* A Producer that generates order events.
* A Kafka Topic that stores events.
* A Consumer that processes events.
* Processed results written to a file.

This project helps understand:

* Producers
* Consumers
* Topics
* Partitions
* Consumer Groups
* Offsets
* Event Streaming
* Fault Tolerance

---

## Architecture

```text
Order Generator (Producer)
          |
          v
    Kafka Topic (orders)
          |
          v
   Order Processor (Consumer)
          |
          v
 processed_orders.json
```

---

## Tech Stack

* Python
* Apache Kafka
* Docker
* kafka-python

---

## Project Structure

```text
kafka-poc/
│
├── docker-compose.yml
├── producer.py
├── consumer.py
├── processed_orders.json
└── requirements.txt
```

---

## Prerequisites

### Install Docker

Verify installation:

```bash
docker --version
```

### Install Python

Verify installation:

```bash
python --version
```

---

## Step 1 - Start Kafka

Start Kafka and ZooKeeper:

```bash
docker compose up -d
```

Verify containers:

```bash
docker ps
```

Expected containers:

```text
zookeeper
kafka
```

---

## Step 2 - Install Dependencies

Create and activate virtual environment:

```bash
python -m venv venv
```

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install kafka-python
```

---

## Step 3 - Create Kafka Topic

Create topic:

```bash
docker exec -it kafka-poc-kafka-1 kafka-topics \
--create \
--topic orders \
--bootstrap-server localhost:9092 \
--partitions 3 \
--replication-factor 1
```

Verify topic:

```bash
docker exec -it kafka-poc-kafka-1 kafka-topics \
--list \
--bootstrap-server localhost:9092
```

Expected output:

```text
orders
```

---

## Step 4 - Run Consumer

Open Terminal 1:

```bash
python consumer.py
```

Expected:

```text
Waiting for messages...
```

---

## Step 5 - Run Producer

Open Terminal 2:

```bash
python producer.py
```

Expected:

```text
Sent: {'order_id': 1234, 'product': 'Laptop', ...}
```

Consumer output:

```text
Processed: {'order_id': 1234, 'product': 'Laptop', 'total_amount': 40000}
```

---

## Producer Responsibilities

The producer:

* Generates random orders.
* Converts Python objects to JSON.
* Sends messages to Kafka topic `orders`.

Example event:

```json
{
  "order_id": 1234,
  "product": "Laptop",
  "price": 40000,
  "quantity": 2
}
```

---

## Consumer Responsibilities

The consumer:

* Reads messages from Kafka.
* Calculates total order amount.
* Writes processed results into:

```text
processed_orders.json
```

Example processed event:

```json
{
  "order_id": 1234,
  "product": "Laptop",
  "total_amount": 80000
}
```

---

## Kafka Concepts Demonstrated

### Topic

A topic is a logical channel used to store events.

Example:

```text
orders
```

---

### Partition

The topic is created with:

```text
3 partitions
```

Partitions enable:

* Parallel processing
* Horizontal scaling
* Distributed consumption

Example:

```text
orders
 ├── Partition 0
 ├── Partition 1
 └── Partition 2
```

---

### Offset

Kafka stores every message with an offset.

Example:

```text
Offset 0
Offset 1
Offset 2
Offset 3
```

Offsets help Kafka track consumer progress.

---

### Consumer Group

Consumer group:

```text
order-group
```

Kafka distributes partitions among consumers within the same group.

Example:

```text
Consumer A → Partition 0
Consumer B → Partition 1
Consumer C → Partition 2
```

---

## Fault Tolerance Test

1. Start producer.
2. Start consumer.
3. Stop consumer.
4. Continue producing messages.
5. Restart consumer.

Observation:

Kafka delivers unprocessed messages after restart.

This demonstrates Kafka durability and offset tracking.

---

## Scaling Test

Start multiple consumers:

```bash
python consumer.py
```

Run the command in multiple terminals.

Kafka automatically distributes partitions among consumers in the same consumer group.

---

## Monitoring Consumer Groups

View consumer group details:

```bash
docker exec -it kafka-poc-kafka-1 kafka-consumer-groups \
--bootstrap-server localhost:9092 \
--describe \
--group order-group
```

Information displayed:

* Consumer IDs
* Partition assignments
* Current offsets
* Lag
* Active consumers

---

## What This POC Teaches

After completing this project, you should understand:

* Event-driven architecture
* Producer-consumer communication
* Kafka topics
* Partitions
* Consumer groups
* Offsets
* Message durability
* Parallel processing
* Distributed systems fundamentals

---

## Real-World Use Cases

Similar patterns are used for:

* Order processing systems
* Payment processing
* Notification services
* Log aggregation
* Fraud detection
* Analytics pipelines
* Recommendation engines
* AI/ML event processing

---

## Key Takeaway

Kafka is not simply a message queue.

Kafka is a distributed event streaming platform that enables:

* High throughput
* Fault tolerance
* Scalability
* Real-time event processing
* Event replay
* Distributed consumer processing

This POC provides the foundation required before exploring advanced topics such as consumer groups, partition assignment, replay, stream processing, and event sourcing.
