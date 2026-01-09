import requests
from pymongo import MongoClient

#connect to mongodb
client =MongoClient("mongodb://localhost:27017/")
#print("Setup done")
#Create or use a database named ProductDB
db=client["ProductDB"]

#create or use collection named products
prodcuts_collections=db["products"]

api_url="https://fakestoreapi.com/products"
#fetch data from api
response=requests.get(api_url)

#Check if the request was successful
if response.status_code==200:
    products_data=response.json() #convert api to pyhtonlist/dict
    print(f"Fetchd {len(products_data)} products from API!")

else:
    print("Failed to fetch data from API")
    products_data=[]


if products_data:
    #insert data into mongodb
    result=prodcuts_collections.insert_many(products_data)
    print(f"Inserted {len(result.inserted_ids)} products into mongodb:")

print("connected to mongodb succesfully!")
