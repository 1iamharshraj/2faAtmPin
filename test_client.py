"""
Test client for 2FA ATM PIN System API.
Demonstrates how to use the API with Python requests.
"""
import requests
import os
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import numpy as np


# API Configuration
API_BASE_URL = "http://localhost:5000"


def create_test_image(filename="test_face.jpg", size=(400, 400)):
    """
    Create a simple test image (for demo purposes).
    In real usage, use actual face photos.
    """
    # Create a simple colored image
    img = Image.new('RGB', size, color=(73, 109, 137))
    d = ImageDraw.Draw(img)
    
    # Draw a simple face representation
    # Head (circle)
    d.ellipse([100, 80, 300, 280], fill=(255, 220, 177), outline=(0, 0, 0))
    
    # Eyes
    d.ellipse([140, 140, 170, 170], fill=(255, 255, 255), outline=(0, 0, 0))
    d.ellipse([230, 140, 260, 170], fill=(255, 255, 255), outline=(0, 0, 0))
    d.ellipse([150, 150, 160, 160], fill=(0, 0, 0))
    d.ellipse([240, 150, 250, 160], fill=(0, 0, 0))
    
    # Nose
    d.line([200, 170, 190, 200], fill=(0, 0, 0), width=2)
    d.line([200, 170, 210, 200], fill=(0, 0, 0), width=2)
    
    # Mouth
    d.arc([160, 200, 240, 250], start=0, end=180, fill=(0, 0, 0), width=2)
    
    img.save(filename)
    print(f"✓ Created test image: {filename}")
    return filename


def test_health():
    """Test health endpoint."""
    print("\n" + "="*60)
    print("Testing Health Check")
    print("="*60)
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_register(account_number, pin, image_path):
    """Test user registration."""
    print("\n" + "="*60)
    print(f"Testing User Registration")
    print("="*60)
    print(f"Account: {account_number}")
    print(f"PIN: {pin}")
    print(f"Image: {image_path}")
    
    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            data = {
                'account_number': account_number,
                'pin': pin
            }
            
            response = requests.post(
                f"{API_BASE_URL}/api/register",
                data=data,
                files=files
            )
        
        print(f"\nStatus Code: {response.status_code}")
        result = response.json()
        print(f"Response: {result}")
        
        if result.get('success'):
            print(f"✅ Registration successful!")
        else:
            print(f"❌ Registration failed: {result.get('message')}")
        
        return result.get('success', False)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_verify(account_number, pin, image_path):
    """Test user verification."""
    print("\n" + "="*60)
    print(f"Testing User Verification")
    print("="*60)
    print(f"Account: {account_number}")
    print(f"PIN: {pin}")
    print(f"Image: {image_path}")
    
    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            data = {
                'account_number': account_number,
                'pin': pin
            }
            
            response = requests.post(
                f"{API_BASE_URL}/api/verify",
                data=data,
                files=files
            )
        
        print(f"\nStatus Code: {response.status_code}")
        result = response.json()
        print(f"Response: {result}")
        
        if result.get('verified'):
            print(f"✅ Verification successful!")
            details = result.get('details', {})
            print(f"   - Account verified: {details.get('account_verified')}")
            print(f"   - PIN verified: {details.get('pin_verified')}")
            print(f"   - Face verified: {details.get('face_verified')}")
        else:
            print(f"❌ Verification failed: {result.get('message')}")
        
        return result.get('verified', False)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_get_users():
    """Test get all users."""
    print("\n" + "="*60)
    print("Testing Get All Users")
    print("="*60)
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/users")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        
        if result.get('success'):
            print(f"✅ Found {result.get('count')} users:")
            for user in result.get('users', []):
                print(f"   - {user.get('account_number')}")
        else:
            print(f"❌ Failed: {result.get('message')}")
        
        return result.get('success', False)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_user_exists(account_number):
    """Test check user exists."""
    print("\n" + "="*60)
    print(f"Testing User Exists: {account_number}")
    print("="*60)
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/user/{account_number}/exists")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response: {result}")
        
        if result.get('exists'):
            print(f"✅ User exists")
        else:
            print(f"ℹ️  User does not exist")
        
        return True
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_delete_user(account_number):
    """Test delete user."""
    print("\n" + "="*60)
    print(f"Testing Delete User: {account_number}")
    print("="*60)
    
    try:
        response = requests.delete(f"{API_BASE_URL}/api/user/{account_number}")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Response: {result}")
        
        if result.get('success'):
            print(f"✅ User deleted")
        else:
            print(f"❌ Failed: {result.get('message')}")
        
        return result.get('success', False)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("🧪 2FA ATM PIN System - API Test Client")
    print("="*60)
    print(f"API URL: {API_BASE_URL}")
    
    # Test data
    account_number = "123456789"
    pin = "1234"
    wrong_pin = "5678"
    
    # Check if API is running
    if not test_health():
        print("\n❌ API is not running!")
        print("Please start the API server first: python app.py")
        return
    
    # Note about test image
    print("\n" + "="*60)
    print("⚠️  NOTE: Face Recognition Test")
    print("="*60)
    print("This test uses a simple drawn image for demonstration.")
    print("For real face recognition testing, you need:")
    print("1. Actual photographs of faces")
    print("2. Good lighting and clear face visibility")
    print("3. Frontal view of the face")
    print("\nThe face_recognition library requires real face photos")
    print("to extract face encodings. The demo image will likely fail.")
    print("="*60)
    
    response = input("\nContinue with demo? (y/n): ")
    if response.lower() != 'y':
        print("\nTo test with real images:")
        print("1. Take a clear face photo (or use existing)")
        print("2. Update image_path in the script")
        print("3. Run the test again")
        return
    
    # Create test image
    image_path = create_test_image()
    
    # Run tests
    print("\n" + "="*60)
    print("Running Test Suite")
    print("="*60)
    
    # Test 1: Register user
    register_success = test_register(account_number, pin, image_path)
    
    # Test 2: Check user exists
    test_user_exists(account_number)
    
    # Test 3: Get all users
    test_get_users()
    
    if register_success:
        # Test 4: Verify with correct PIN and image
        test_verify(account_number, pin, image_path)
        
        # Test 5: Verify with wrong PIN
        test_verify(account_number, wrong_pin, image_path)
        
        # Test 6: Delete user
        test_delete_user(account_number)
        
        # Test 7: Verify user is deleted
        test_user_exists(account_number)
    
    # Summary
    print("\n" + "="*60)
    print("✅ Test Suite Complete")
    print("="*60)
    print("\nFor production testing, use real face images!")
    print("See README.md for more information.")
    
    # Cleanup
    if os.path.exists(image_path):
        os.remove(image_path)
        print(f"\n✓ Cleaned up test image: {image_path}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user.")
    except Exception as e:
        print(f"\n\n❌ Test error: {e}")

