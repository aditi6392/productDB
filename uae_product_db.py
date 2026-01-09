import requests
import os
from pymongo import MongoClient

from product_db import client

#connecct to mongo db
MONGO_URI=os.getenv("MONGO_URI")
API_URL=os.getenv("API_URL")

client=MongoClient(MONGO_URI)

db=client["UAE_ProductDB"]

products_collections=db["products"]



response=requests.get(API_URL)

if response.status_code==200:
    products_data=response.json()

    #add afiled to indicate market
    for product in products_data:
        product["market"]="UAE"

    print(f"Fetched {len(products_data)} UAE products from API")
else:
    print("failed to fetch dat")
    products_data=[]

if products_data:
    result=products_collections.insert_many(products_data);
    print(f"Inserted {len(result.inserted_ids)} UAE products")