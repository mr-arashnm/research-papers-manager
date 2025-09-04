from pymongo import MongoClient
from bson import ObjectId

class User:
    def __init__(self, db):
        self.collection = db["users"]
    
    def create_user(self, user_data):
        return self.collection.insert_one(user_data)
    
    def find_by_username(self, username):
        return self.collection.find_one({"username": username})
    
    def find_by_id(self, user_id):
        return self.collection.find_one({"_id": ObjectId(user_id)})