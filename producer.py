from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

products = [
    "Laptop",
    "Mouse",
    "Keyboard",
    "Phone",
    "Monitor"
]

while True:
    order = {
        "order_id": random.randint(1000, 9999),
        "product": random.choice(products),
        "price": random.randint(500, 50000),
        "quantity": random.randint(1, 5)
    }

    producer.send('orders', value=order)

    print(f"Sent: {order}")

    time.sleep(2)