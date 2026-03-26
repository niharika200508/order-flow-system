from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["myDatabase"]

products_collection = db["products"]
orders_collection = db["orders"]

# Insert sample products (only once)
def init_products():
    if products_collection.count_documents({}) == 0:
        products_collection.insert_many([
            {"name": "Book", "price": 100},
            {"name": "Phone", "price": 500}
        ])
        print("Sample products inserted!")

# Call this once when starting app
init_products()


# ✅ Get products
def get_products():
    products = list(products_collection.find({}, {"_id": 0}))
    return products


# ✅ Save order
def save_order(total, prediction):
    orders_collection.insert_one({
        "total": total,
        "prediction": prediction
    })