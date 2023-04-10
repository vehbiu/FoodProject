from enum import Enum
from pymongo import  MongoClient
from bson.objectid import ObjectId
from dataclasses import dataclass

conn = MongoClient("mongodb+srv://USERNAME:PASSWORD@CLUSTER_URL/")
db = conn.FoodTracker
users = db.users


class FindBy(Enum):
    ID = 1
    NAME = 2
    EMAIL = 3


@dataclass
class User:
    _id: ObjectId
    uname: str
    passw: str
    email: str

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
    
    def to_dict(self):
        return self.__dict__
    
    @classmethod
    def find_by(cls, find_by: FindBy, value: str):
        user = None
        match find_by:
            case FindBy.ID:
                user = users.find_one({"_id": ObjectId(value)})
            case FindBy.NAME:
                user = users.find_one({"name": value})
            case FindBy.EMAIL:
                user = users.find_one({"email": value.lower()})
        if not user:
            return None
        return cls.from_dict(user)
                

    @classmethod
    def create_new(cls, uname, passw, email):
        data = users.insert_one({"uname": uname, "passw": passw, "email": email.lower()})
        return cls(data.inserted_id, uname, passw, email)
