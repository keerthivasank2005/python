
from pymongo import mongoClient

mongo_url = "mongodb://localhost:27017"
mongoCollection = mongoClient(mongo_url)

myDB = mongoCollection["Python"]    
myCollection = myDB["ProductsDetails"] 
                                                        
ProductData = [
    {
        "ProductName": "Laptop",
        "ProductModal": "macbook pro",
        "Price": 1000,
        "Stock": 50
    }
]

def createMultipleUser(productData):
    print(productData)
    myCollection.insert_many(ProductData)
    print("Data inserted successfully")

createMultipleUser(ProductData)
                                                      