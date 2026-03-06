from fastapi import FastAPI
from database import collection
from datetime import datetime,timedelta

app= FastAPI()

@app.get("/sales")
async def sales_by_date(
    date:str|None=None,
    start_date:str|None=None,
    end_date:str|None=None):

    if date:
        start = datetime.fromisoformat(date)
        end = start + timedelta(days=1)

        pipeline = [
            {
                "$match": {
                    "order_date": {
                        "$gte": start,
                        "$lt": end
                    }
                }
            },
            {
                "$group": {
                    "_id": None,
                    "total_sales": {"$sum": "$total_amount"},
                    "orders": {"$sum": 1}
                }
            }
        ]

    elif start_date and end_date:

        start = datetime.fromisoformat(start_date)
        end = datetime.fromisoformat(end_date) + timedelta(days=1)

        pipeline = [
          {
            "$match": {
                "order_date":{
                    "$gte":start,
                    "$lt":end
                }
            }
          },
          {
            "$group": {
                "_id": {
                    "$dateToString": {
                        "format": "%Y-%m-%d",
                        "date": "$order_date"
                    }
                },
                "total_sales": {"$sum": "$total_amount"},
                "orders": {"$sum": 1}
            }
          },
          {
            "$sort": {"_id": 1}
          }
        ]


    orders = await collection.aggregate(pipeline).to_list(length=None)

    return {
        "orders":orders
    }

@app.get("/sales/top_customer")
async def biggest_spending_customer():

    pipeline = [
        {
            "$group": {
                "_id": "$customer_id",
                "total_spent": {"$sum": "$total_amount"},
                "orders": {"$sum": 1},
                "last_order_date": {"$max": "$order_date"}
            }
        },
        {
            "$sort": {"total_spent": -1}
        },
        {
            "$limit": 5
        }
    ]

    customers= await collection.aggregate(pipeline).to_list(length=None)

    return {"top_customers": customers}

@app.get("/sales/top_cities")
async def top_cities():

    pipeline =[
        {
            "$group":{
                "_id":"$city",
                "total_sales":{"$sum":"$total_amount"},
                "order":{"$sum":1},
                "average_orders": {"$avg": "$total_amount"}
            }
        },
        {
            "$sort": {"total_sales": -1}
        }
       
    ]

    cities = await collection.aggregate(pipeline).to_list(length=None)

    return {
        "top_cities":cities
    }

# @app.get("/cities/count")
# async def total_cities():

#     cities = await collection.distinct("city")

#     return {
#         "total_cities": len(cities)
#     }
