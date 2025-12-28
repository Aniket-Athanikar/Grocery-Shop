from pymongo import MongoClient

# Connect to your MongoDB cluster
client = MongoClient("mongodb+srv://athanikaraniket494:India123@cluster0.keemokp.mongodb.net")

# List all databases
print("Databases:")
for db_name in client.list_database_names():
    print(f" - {db_name}")

# Choose a database (replace 'catalog' with your database name if different)
db = client.catalog
prod_table = db["products"]
# List all collections in this database
print("\nCollections in database 'catalog':")
for collection_name in db.list_collection_names():
    print(f" - {collection_name}")
