
from pymongo import MongoClient
from bson import ObjectId

mongo_url = "mongodb://localhost:27017"
mongoCollection = MongoClient(mongo_url)

myDB = mongoCollection["Python"]    
myCollection = myDB["ProductsDetails"] 
                                                        
ProductData = [
    
    {
        "ProductName": "Mobile",
        "ProductModal": "iPhone 13",
        "Price": 800,
        "Stock": 100
    },
    {
        "ProductName": "Headphones",
        "ProductModal": "Sony WH-1000XM4",
        "Price": 350,
        "Stock": 200
    },
    {
        "ProductName": "Smartwatch",
        "ProductModal": "Apple Watch Series 7",
        "Price": 400,
        "Stock": 150
    },
    {
        "ProductName": "Tablet",
        "ProductModal": "iPad Pro",
        "Price": 900,
        "Stock": 80
    },
    {
        "ProductName": "Camera",
        "ProductModal": "Canon EOS R5",
        "Price": 3500,
        "Stock": 30
    },
    {
        "ProductName": "Gaming Console",
        "ProductModal": "PlayStation 5",
        "Price": 500,
        "Stock": 120
    },
    {
        "ProductName": "Smart TV",
        "ProductModal": "Samsung QLED 4K",
        "Price": 1500,
        "Stock": 60
    },
    {
        "ProductName": "Bluetooth Speaker",
        "ProductModal": "JBL Flip 5",
        "Price": 120,
        "Stock": 300
    },
    {
        "ProductName": "External Hard Drive",
        "ProductModal": "Seagate Backup Plus",
        "Price": 80,
        "Stock": 250
    }

]

# def createMultipleUser(productData):
#     print(productData)
#     myCollection.insert_many(ProductData)
#     print("Data inserted successfully")

# createMultipleUser(ProductData)

# def getAllUsersData():
#     productsdetails = myCollection.find()
#     for i in productsdetails:
#         print(i)

# getAllUsersData()


# def getSpecificUser(userId):
#     print("usedId")
#     checkUser = myCollection.find({"_id":ObjectId(userId)})
#     for i in checkUser:
#         print(i)

# getSpecificUser("6a217de9ff5eeaa0e9a60e13")   #iphone 13


def deleteUser(userId):
    checkUser = myCollection.delete_one({"_id":ObjectId(userId)})
    print("User deleted successfully")

deleteUser("6a217de9ff5eeaa0e9a60e13")