# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            authSource="admin"
        )    
            
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            if not isinstance(data,dict) or not data:
                return False
            
            result = self.collection.insert_one(data)
            return result.acknowledged
        
        except Exception as e:
            print("Create error:", e)
            return False
                  
    # Create method to implement the R in CRUD.
    def read(self, query):
        try:
            results = self.collection.find(query)
            return list(results)
    
        except Exception as e:
            print("Read error:", e)
            return []
        
            # Update existing documents in the collection.
    def update(self, query, data):
        try:
            if not query or not data:
                return 0

            result = self.collection.update_many(
                query, {"$set": data}
            )
            return result.modified_count

        except Exception as e:
            print("Update error:", e)
            return 0

    # Delete matching documents from the collection.
    def delete(self, query):
        try:
            if not query:
                return 0

            result = self.collection.delete_many(query)
            return result.deleted_count

        except Exception as e:
            print("Delete error:", e)
            return 0