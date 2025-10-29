"""
Setup script for 2FA ATM PIN System.
Run this to generate encryption key and validate setup.
"""
import os
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    try:
        # Try to set UTF-8 encoding for console
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    except:
        # If that fails, we'll just avoid emojis
        pass

from cryptography.fernet import Fernet


def generate_env_file():
    """Generate .env file if it doesn't exist."""
    if os.path.exists('.env'):
        print("✓ .env file already exists")
        response = input("Do you want to generate a new FERNET_KEY? (y/n): ")
        if response.lower() != 'y':
            return
    
    # Generate Fernet key
    fernet_key = Fernet.generate_key().decode('utf-8')
    
    print("\n" + "="*60)
    print("🔐 GENERATED FERNET KEY")
    print("="*60)
    print(f"\n{fernet_key}\n")
    print("⚠️  IMPORTANT: Store this key securely!")
    print("⚠️  Never commit it to version control!")
    print("="*60 + "\n")
    
    # Ask for MongoDB URI
    print("MongoDB Configuration:")
    print("-" * 60)
    mongo_uri = input("Enter your MongoDB URI (or press Enter for default local): ").strip()
    if not mongo_uri:
        mongo_uri = "mongodb://localhost:27017/"
    
    db_name = input("Enter database name (press Enter for 'atm_2fa'): ").strip()
    if not db_name:
        db_name = "atm_2fa"
    
    face_threshold = input("Enter face matching threshold (press Enter for '0.6'): ").strip()
    if not face_threshold:
        face_threshold = "0.6"
    
    # Create .env file
    env_content = f"""# MongoDB Configuration
MONGO_URI={mongo_uri}

# Database name
DB_NAME={db_name}

# Fernet encryption key
# WARNING: KEEP THIS SECRET! Never commit to version control
FERNET_KEY={fernet_key}

# Face matching threshold (0.0 to 1.0, lower = stricter)
FACE_THRESHOLD={face_threshold}

# Flask Configuration
PORT=5000
DEBUG=False
"""
    
    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print("\n✓ .env file created successfully!")
    print("✓ Configuration saved\n")


def check_dependencies():
    """Check if required dependencies are installed."""
    print("\nChecking dependencies...")
    print("-" * 60)
    
    required_modules = [
        'flask',
        'flask_cors',
        'pymongo',
        'bcrypt',
        'cryptography',
        'face_recognition',
        'PIL',
        'dotenv'
    ]
    
    missing = []
    for module in required_modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError:
            print(f"✗ {module} (missing)")
            missing.append(module)
    
    if missing:
        print("\n⚠️  Missing dependencies detected!")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("\n✓ All dependencies installed!\n")
    return True


def test_mongodb_connection():
    """Test MongoDB connection."""
    print("\nTesting MongoDB connection...")
    print("-" * 60)
    
    from dotenv import load_dotenv
    load_dotenv()
    
    mongo_uri = os.getenv('MONGO_URI')
    if not mongo_uri:
        print("✗ MONGO_URI not found in .env file")
        return False
    
    try:
        from pymongo import MongoClient
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print(f"✓ Connected to MongoDB: {mongo_uri[:50]}...")
        client.close()
        return True
    except Exception as e:
        print(f"✗ MongoDB connection failed: {e}")
        return False


def main():
    """Main setup function."""
    print("\n" + "="*60)
    print("🚀 2FA ATM PIN System - Setup")
    print("="*60 + "\n")
    
    # Step 1: Generate .env file
    print("Step 1: Configuration")
    print("-" * 60)
    generate_env_file()
    
    # Step 2: Check dependencies
    print("\nStep 2: Dependencies")
    print("-" * 60)
    deps_ok = check_dependencies()
    
    if not deps_ok:
        print("\n⚠️  Please install missing dependencies first!")
        sys.exit(1)
    
    # Step 3: Test MongoDB
    print("Step 3: Database Connection")
    print("-" * 60)
    db_ok = test_mongodb_connection()
    
    # Summary
    print("\n" + "="*60)
    print("📊 Setup Summary")
    print("="*60)
    print(f"Configuration: ✓")
    print(f"Dependencies: {'✓' if deps_ok else '✗'}")
    print(f"Database: {'✓' if db_ok else '✗'}")
    print("="*60 + "\n")
    
    if deps_ok and db_ok:
        print("✅ Setup completed successfully!")
        print("\nNext steps:")
        print("1. Run the API server: python app.py")
        print("2. Test endpoints with cURL or Python requests")
        print("3. See README.md for API documentation")
    else:
        print("⚠️  Setup incomplete. Please fix the issues above.")
    
    print()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Error during setup: {e}")
        sys.exit(1)

