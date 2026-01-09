import os

import requests
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

API_URL=os.getenv("API_URL")
MONGO_URI=os.getenv("MONGO_URL")

client=MongoClient(MONGO_URI)
db=client["ProductDB"]

#create or use collection named products
prodcuts_collections=db["products"]



#fetch data from api
response=requests.get(API_URL)


if response.status_code==200:
    products_data=response.json()
    print(f"Fetchd {len(products_data)} products from API!")

else:
    print("Failed to fetch data from API")
    products_data=[]


if products_data:
    #insert data into mongodb
    result=prodcuts_collections.insert_many(products_data)
    print(f"Inserted {len(result.inserted_ids)} products into mongodb:")

print("connected to mongodb succesfully!")
