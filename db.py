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
    name: str
    passw: str
    email: str

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
    
    def to_dict(self):
        return self.__dict__
    
    @classmethod
    def create_new(cls, name, passw, email):

        return cls(ObjectId(), name, passw, email)