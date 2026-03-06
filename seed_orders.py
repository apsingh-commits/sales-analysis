import json
import asyncio
from database import collection
from datetime import datetime

async def seed_orders():

    orders = []

    with open("orders_10k.jsonl", "r") as file:
        for line in file:
            order = json.loads(line)
            
    # convert string → datetime
            order["order_date"] = datetime.fromisoformat(
            order["order_date"].replace("Z", "+00:00"))

            orders.append(order)

    await collection.insert_many(orders)

    print("Orders inserted successfully")

asyncio.run(seed_orders())






#   orders =[]
#     with open("orders_10k.jsonl","r") as file:
#         for line in file:
#             order = json.loads(line)

#             order["order_date"] = datetime.fromisoformat(order["order_date"].replace("Z","+00:00"))
#             orders.append(order)

#     await collection.insert_many(orders)

# asyncio.run(seed_orders())
