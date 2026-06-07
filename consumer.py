from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'orders',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='order-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Waiting for messages...\n")

for message in consumer:
    order = message.value

    processed_order = {
        "order_id": order["order_id"],
        "product": order["product"],
        "total_amount": order["price"] * order["quantity"]
    }

    print(f"Processed: {processed_order}")

    with open("processed_orders.json", "a") as f:
        f.write(json.dumps(processed_order) + "\n")