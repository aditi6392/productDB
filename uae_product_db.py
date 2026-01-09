import requests
from pymongo import MongoClient

#connecct to mongo db
client=MongoClient("mongodb://localhost:27017/")

db=client["UAE_ProductDB"]

products_collections=db["products"]

api_url="https://fakestoreapi.com/products"

response=requests.get(api_url)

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