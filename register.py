"""
User registration logic.
"""
import os
from typing import Optional, Dict, Any
from utils import (
    hash_pin, 
    extract_face_encoding, 
    extract_face_encoding_from_bytes,
    encrypt_face_encoding,
    validate_pin_format,
    validate_account_number
)
from db import Database


def register_user(
    db: Database, 
    account_number: str, 
    pin: str, 
    image_path: Optional[str] = None,
    image_bytes: Optional[bytes] = None,
    fernet_key: str = None
) -> Dict[str, Any]:
    """
    Register a new user with account number, PIN, and face image.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN (4-6 digits)
        image_path: Path to face image (optional if image_bytes provided)
        image_bytes: Face image as bytes (optional if image_path provided)
        fernet_key: Fernet encryption key
        
    Returns:
        dict: {
            'success': bool,
            'message': str,
            'account_number': str (if successful)
        }
    """
    # Validate account number
    is_valid, error_msg = validate_account_number(account_number)
    if not is_valid:
        return {'success': False, 'message': error_msg}
    
    # Validate PIN format
    is_valid, error_msg = validate_pin_format(pin)
    if not is_valid:
        return {'success': False, 'message': error_msg}
    
    # Check if user already exists
    if db.user_exists(account_number):
        return {
            'success': False, 
            'message': f"Account number {account_number} already exists"
        }
    
    # Extract face encoding
    if image_path:
        if not os.path.exists(image_path):
            return {'success': False, 'message': f"Image file not found: {image_path}"}
        face_encoding = extract_face_encoding(image_path)
    elif image_bytes:
        face_encoding = extract_face_encoding_from_bytes(image_bytes)
    else:
        return {'success': False, 'message': "Either image_path or image_bytes must be provided"}
    
    if face_encoding is None:
        return {
            'success': False, 
            'message': "No face detected in image. Please provide a clear face image."
        }
    
    # Hash PIN
    pin_hash = hash_pin(pin)
    
    # Encrypt face encoding
    if not fernet_key:
        return {'success': False, 'message': "Encryption key not provided"}
    
    encrypted_face = encrypt_face_encoding(face_encoding, fernet_key)
    
    # Store in database
    success, message = db.insert_user(account_number, pin_hash, encrypted_face)
    
    if success:
        return {
            'success': True,
            'message': message,
            'account_number': account_number
        }
    else:
        return {'success': False, 'message': message}


def register_user_from_file(
    db: Database,
    account_number: str,
    pin: str,
    image_path: str,
    fernet_key: str
) -> Dict[str, Any]:
    """
    Register a user from an image file.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN
        image_path: Path to face image
        fernet_key: Fernet encryption key
        
    Returns:
        dict: Registration result
    """
    return register_user(db, account_number, pin, image_path=image_path, fernet_key=fernet_key)


def register_user_from_bytes(
    db: Database,
    account_number: str,
    pin: str,
    image_bytes: bytes,
    fernet_key: str
) -> Dict[str, Any]:
    """
    Register a user from image bytes.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN
        image_bytes: Face image as bytes
        fernet_key: Fernet encryption key
        
    Returns:
        dict: Registration result
    """
    return register_user(db, account_number, pin, image_bytes=image_bytes, fernet_key=fernet_key)

