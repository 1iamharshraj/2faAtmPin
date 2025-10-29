"""
Utility functions for cryptography and face recognition operations.
"""
import os
import base64
import bcrypt
import face_recognition
from cryptography.fernet import Fernet
from typing import Optional, List
import numpy as np


def generate_fernet_key() -> str:
    """
    Generate a new Fernet encryption key.
    
    Returns:
        str: Base64-encoded Fernet key
    """
    return Fernet.generate_key().decode('utf-8')


def get_fernet_cipher(key: str) -> Fernet:
    """
    Get a Fernet cipher instance from a key string.
    
    Args:
        key: Base64-encoded Fernet key string
        
    Returns:
        Fernet: Cipher instance for encryption/decryption
    """
    return Fernet(key.encode('utf-8'))


def hash_pin(pin: str) -> str:
    """
    Hash a PIN using bcrypt.
    
    Args:
        pin: Plain text PIN
        
    Returns:
        str: Base64-encoded bcrypt hash
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pin.encode('utf-8'), salt)
    return base64.b64encode(hashed).decode('utf-8')


def verify_pin(pin: str, hashed_pin: str) -> bool:
    """
    Verify a PIN against its bcrypt hash.
    
    Args:
        pin: Plain text PIN to verify
        hashed_pin: Base64-encoded bcrypt hash
        
    Returns:
        bool: True if PIN matches, False otherwise
    """
    try:
        hashed_bytes = base64.b64decode(hashed_pin.encode('utf-8'))
        return bcrypt.checkpw(pin.encode('utf-8'), hashed_bytes)
    except Exception as e:
        print(f"Error verifying PIN: {e}")
        return False


def extract_face_encoding(image_path: str) -> Optional[np.ndarray]:
    """
    Extract face encoding (128-d vector) from an image file.
    
    Args:
        image_path: Path to image file
        
    Returns:
        np.ndarray or None: 128-dimensional face encoding, or None if no face found
    """
    try:
        # Load image
        image = face_recognition.load_image_file(image_path)
        
        # Get face encodings
        encodings = face_recognition.face_encodings(image)
        
        if len(encodings) == 0:
            print("No face found in image")
            return None
        
        if len(encodings) > 1:
            print(f"Warning: Multiple faces found ({len(encodings)}), using first one")
        
        return encodings[0]
    
    except Exception as e:
        print(f"Error extracting face encoding: {e}")
        return None


def extract_face_encoding_from_bytes(image_bytes: bytes) -> Optional[np.ndarray]:
    """
    Extract face encoding from image bytes.
    
    Args:
        image_bytes: Image data as bytes
        
    Returns:
        np.ndarray or None: 128-dimensional face encoding, or None if no face found
    """
    try:
        import io
        from PIL import Image
        
        # Convert bytes to image
        image = Image.open(io.BytesIO(image_bytes))
        image_np = np.array(image)
        
        # Get face encodings
        encodings = face_recognition.face_encodings(image_np)
        
        if len(encodings) == 0:
            print("No face found in image")
            return None
        
        if len(encodings) > 1:
            print(f"Warning: Multiple faces found ({len(encodings)}), using first one")
        
        return encodings[0]
    
    except Exception as e:
        print(f"Error extracting face encoding from bytes: {e}")
        return None


def encrypt_face_encoding(encoding: np.ndarray, fernet_key: str) -> str:
    """
    Encrypt a face encoding using Fernet symmetric encryption.
    
    Args:
        encoding: 128-d numpy array (face encoding)
        fernet_key: Base64-encoded Fernet key
        
    Returns:
        str: Base64-encoded encrypted data
    """
    cipher = get_fernet_cipher(fernet_key)
    
    # Convert numpy array to bytes
    encoding_bytes = encoding.tobytes()
    
    # Encrypt
    encrypted = cipher.encrypt(encoding_bytes)
    
    # Encode to base64 for storage
    return base64.b64encode(encrypted).decode('utf-8')


def decrypt_face_encoding(encrypted_encoding: str, fernet_key: str) -> Optional[np.ndarray]:
    """
    Decrypt a face encoding.
    
    Args:
        encrypted_encoding: Base64-encoded encrypted face encoding
        fernet_key: Base64-encoded Fernet key
        
    Returns:
        np.ndarray or None: Decrypted 128-d face encoding, or None on error
    """
    try:
        cipher = get_fernet_cipher(fernet_key)
        
        # Decode from base64
        encrypted_bytes = base64.b64decode(encrypted_encoding.encode('utf-8'))
        
        # Decrypt
        decrypted_bytes = cipher.decrypt(encrypted_bytes)
        
        # Convert back to numpy array (128-d float64)
        encoding = np.frombuffer(decrypted_bytes, dtype=np.float64)
        
        return encoding
    
    except Exception as e:
        print(f"Error decrypting face encoding: {e}")
        return None


def compare_faces(encoding1: np.ndarray, encoding2: np.ndarray, threshold: float = 0.6) -> bool:
    """
    Compare two face encodings using euclidean distance.
    
    Args:
        encoding1: First face encoding
        encoding2: Second face encoding
        threshold: Maximum distance to consider a match (default: 0.6)
        
    Returns:
        bool: True if faces match (distance <= threshold), False otherwise
    """
    try:
        # Calculate euclidean distance
        distance = np.linalg.norm(encoding1 - encoding2)
        
        print(f"Face comparison distance: {distance:.4f} (threshold: {threshold})")
        
        return distance <= threshold
    
    except Exception as e:
        print(f"Error comparing faces: {e}")
        return False


def validate_pin_format(pin: str) -> tuple[bool, str]:
    """
    Validate PIN format.
    
    Args:
        pin: PIN string to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not pin:
        return False, "PIN is required"
    
    if not pin.isdigit():
        return False, "PIN must contain only digits"
    
    if len(pin) < 4 or len(pin) > 6:
        return False, "PIN must be 4-6 digits"
    
    return True, ""


def validate_account_number(acc_no: str) -> tuple[bool, str]:
    """
    Validate account number format.
    
    Args:
        acc_no: Account number to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not acc_no:
        return False, "Account number is required"
    
    if not acc_no.isdigit():
        return False, "Account number must contain only digits"
    
    if len(acc_no) < 6:
        return False, "Account number must be at least 6 digits"
    
    return True, ""

