"""
User verification logic.
"""
import os
from typing import Optional, Dict, Any
from utils import (
    verify_pin,
    extract_face_encoding,
    extract_face_encoding_from_bytes,
    decrypt_face_encoding,
    compare_faces,
    validate_pin_format,
    validate_account_number
)
from db import Database


def verify_user(
    db: Database,
    account_number: str,
    pin: str,
    image_path: Optional[str] = None,
    image_bytes: Optional[bytes] = None,
    fernet_key: str = None,
    face_threshold: float = 0.6
) -> Dict[str, Any]:
    """
    Verify a user with account number, PIN, and face image.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN to verify
        image_path: Path to face image (optional if image_bytes provided)
        image_bytes: Face image as bytes (optional if image_path provided)
        fernet_key: Fernet encryption key
        face_threshold: Face matching threshold (default: 0.6)
        
    Returns:
        dict: {
            'success': bool,
            'verified': bool,
            'message': str,
            'details': {
                'account_verified': bool,
                'pin_verified': bool,
                'face_verified': bool
            }
        }
    """
    details = {
        'account_verified': False,
        'pin_verified': False,
        'face_verified': False
    }
    
    # Validate account number
    is_valid, error_msg = validate_account_number(account_number)
    if not is_valid:
        return {
            'success': False,
            'verified': False,
            'message': error_msg,
            'details': details
        }
    
    # Validate PIN format
    is_valid, error_msg = validate_pin_format(pin)
    if not is_valid:
        return {
            'success': False,
            'verified': False,
            'message': error_msg,
            'details': details
        }
    
    # Check if user exists
    user = db.get_user(account_number)
    if not user:
        return {
            'success': False,
            'verified': False,
            'message': f"Account number {account_number} not found",
            'details': details
        }
    
    details['account_verified'] = True
    
    # Verify PIN
    if not verify_pin(pin, user['pin_hash']):
        return {
            'success': True,
            'verified': False,
            'message': "Invalid PIN",
            'details': details
        }
    
    details['pin_verified'] = True
    
    # Extract face encoding from provided image
    if image_path:
        if not os.path.exists(image_path):
            return {
                'success': False,
                'verified': False,
                'message': f"Image file not found: {image_path}",
                'details': details
            }
        current_face_encoding = extract_face_encoding(image_path)
    elif image_bytes:
        current_face_encoding = extract_face_encoding_from_bytes(image_bytes)
    else:
        return {
            'success': False,
            'verified': False,
            'message': "Either image_path or image_bytes must be provided",
            'details': details
        }
    
    if current_face_encoding is None:
        return {
            'success': False,
            'verified': False,
            'message': "No face detected in provided image. Please provide a clear face image.",
            'details': details
        }
    
    # Decrypt stored face encoding
    if not fernet_key:
        return {
            'success': False,
            'verified': False,
            'message': "Encryption key not provided",
            'details': details
        }
    
    stored_face_encoding = decrypt_face_encoding(
        user['encrypted_face_encoding'], 
        fernet_key
    )
    
    if stored_face_encoding is None:
        return {
            'success': False,
            'verified': False,
            'message': "Failed to decrypt stored face encoding",
            'details': details
        }
    
    # Compare faces
    faces_match = compare_faces(
        current_face_encoding, 
        stored_face_encoding, 
        threshold=face_threshold
    )
    
    if not faces_match:
        return {
            'success': True,
            'verified': False,
            'message': "Face does not match",
            'details': details
        }
    
    details['face_verified'] = True
    
    # All verifications passed
    return {
        'success': True,
        'verified': True,
        'message': f"User {account_number} verified successfully",
        'details': details
    }


def verify_user_from_file(
    db: Database,
    account_number: str,
    pin: str,
    image_path: str,
    fernet_key: str,
    face_threshold: float = 0.6
) -> Dict[str, Any]:
    """
    Verify a user from an image file.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN
        image_path: Path to face image
        fernet_key: Fernet encryption key
        face_threshold: Face matching threshold
        
    Returns:
        dict: Verification result
    """
    return verify_user(
        db, 
        account_number, 
        pin, 
        image_path=image_path, 
        fernet_key=fernet_key,
        face_threshold=face_threshold
    )


def verify_user_from_bytes(
    db: Database,
    account_number: str,
    pin: str,
    image_bytes: bytes,
    fernet_key: str,
    face_threshold: float = 0.6
) -> Dict[str, Any]:
    """
    Verify a user from image bytes.
    
    Args:
        db: Database instance
        account_number: User's account number
        pin: User's PIN
        image_bytes: Face image as bytes
        fernet_key: Fernet encryption key
        face_threshold: Face matching threshold
        
    Returns:
        dict: Verification result
    """
    return verify_user(
        db, 
        account_number, 
        pin, 
        image_bytes=image_bytes, 
        fernet_key=fernet_key,
        face_threshold=face_threshold
    )

