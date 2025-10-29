"""
Database operations for MongoDB.
"""
import os
from typing import Optional, Dict, Any
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, DuplicateKeyError


class Database:
    """MongoDB database wrapper."""
    
    def __init__(self, mongo_uri: str, db_name: str = "atm_2fa"):
        """
        Initialize database connection.
        
        Args:
            mongo_uri: MongoDB connection string
            db_name: Database name (default: atm_2fa)
        """
        self.client = None
        self.db = None
        self.users_collection = None
        self.mongo_uri = mongo_uri
        self.db_name = db_name
        
    def connect(self) -> bool:
        """
        Connect to MongoDB.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            self.client = MongoClient(self.mongo_uri, serverSelectionTimeoutMS=5000)
            
            # Test connection
            self.client.admin.command('ping')
            
            self.db = self.client[self.db_name]
            self.users_collection = self.db['users']
            
            # Create unique index on account_number
            self.users_collection.create_index('account_number', unique=True)
            
            print(f"Successfully connected to MongoDB database: {self.db_name}")
            return True
            
        except ConnectionFailure as e:
            print(f"Failed to connect to MongoDB: {e}")
            return False
        except Exception as e:
            print(f"Error connecting to database: {e}")
            return False
    
    def disconnect(self):
        """Close database connection."""
        if self.client:
            self.client.close()
            print("Disconnected from MongoDB")
    
    def insert_user(self, account_number: str, pin_hash: str, 
                    encrypted_face_encoding: str) -> tuple[bool, str]:
        """
        Insert a new user into the database.
        
        Args:
            account_number: User's account number
            pin_hash: Bcrypt-hashed PIN
            encrypted_face_encoding: Fernet-encrypted face encoding
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            user_doc = {
                'account_number': account_number,
                'pin_hash': pin_hash,
                'encrypted_face_encoding': encrypted_face_encoding
            }
            
            result = self.users_collection.insert_one(user_doc)
            
            if result.inserted_id:
                return True, f"User registered successfully with account number: {account_number}"
            else:
                return False, "Failed to insert user"
                
        except DuplicateKeyError:
            return False, f"Account number {account_number} already exists"
        except Exception as e:
            return False, f"Error inserting user: {str(e)}"
    
    def get_user(self, account_number: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a user by account number.
        
        Args:
            account_number: User's account number
            
        Returns:
            dict or None: User document if found, None otherwise
        """
        try:
            user = self.users_collection.find_one({'account_number': account_number})
            return user
        except Exception as e:
            print(f"Error retrieving user: {e}")
            return None
    
    def user_exists(self, account_number: str) -> bool:
        """
        Check if a user exists.
        
        Args:
            account_number: User's account number
            
        Returns:
            bool: True if user exists, False otherwise
        """
        try:
            count = self.users_collection.count_documents({'account_number': account_number})
            return count > 0
        except Exception as e:
            print(f"Error checking user existence: {e}")
            return False
    
    def delete_user(self, account_number: str) -> tuple[bool, str]:
        """
        Delete a user from the database.
        
        Args:
            account_number: User's account number
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            result = self.users_collection.delete_one({'account_number': account_number})
            
            if result.deleted_count > 0:
                return True, f"User {account_number} deleted successfully"
            else:
                return False, f"User {account_number} not found"
                
        except Exception as e:
            return False, f"Error deleting user: {str(e)}"
    
    def get_all_users(self) -> list:
        """
        Get all users (excluding sensitive data).
        
        Returns:
            list: List of user documents with only account numbers
        """
        try:
            users = self.users_collection.find({}, {'account_number': 1, '_id': 0})
            return list(users)
        except Exception as e:
            print(f"Error retrieving users: {e}")
            return []


# Global database instance
db_instance = None


def get_db(mongo_uri: str, db_name: str = "atm_2fa") -> Optional[Database]:
    """
    Get or create database instance (singleton pattern).
    
    Args:
        mongo_uri: MongoDB connection string
        db_name: Database name
        
    Returns:
        Database or None: Database instance if successful, None otherwise
    """
    global db_instance
    
    if db_instance is None:
        db_instance = Database(mongo_uri, db_name)
        if not db_instance.connect():
            return None
    
    return db_instance

