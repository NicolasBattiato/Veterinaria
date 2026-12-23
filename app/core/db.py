import os
from mongoengine import connect, get_db
from mongoengine.connection import get_connection

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "xp_clinic_v01")

class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._connected = False
        return cls._instance
    
    def connect_db(self):
        if self._connected:
            return get_db()
        
        try:
            connect(
                db=MONGO_DB,
                host=MONGO_URL,
                alias="default"
            )
            get_connection().admin.command("ping")
            self._connected = True
            print(f"Conexión a MongoDB establecida: {MONGO_DB}")
            return get_db()
        
        except Exception as e:
            print(f"Error al conectarse a MongoDB: {e}")
            raise
        
    def get_db(self):
        if not self._connected:
            return self.connect_db()
        return get_db()
    
db = Database()      