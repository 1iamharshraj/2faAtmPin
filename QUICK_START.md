# Quick Start Guide - 2FA ATM PIN System

## 🚀 5-Minute Setup

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Setup Configuration

```bash
# Run setup script (interactive)
python setup.py
```

Or manually:

```bash
# Copy template
cp .env.example .env

# Generate key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# Edit .env and add your MongoDB URI and the generated key
```

### 3. Start API Server

```bash
python app.py
```

Server runs at: `http://localhost:5000`

## 📡 Test with cURL

### Register User
```bash
curl -X POST http://localhost:5000/api/register \
  -F "account_number=123456" \
  -F "pin=1234" \
  -F "image=@path/to/your/face_photo.jpg"
```

### Verify User
```bash
curl -X POST http://localhost:5000/api/verify \
  -F "account_number=123456" \
  -F "pin=1234" \
  -F "image=@path/to/your/face_photo.jpg"
```

### List Users
```bash
curl http://localhost:5000/api/users
```

## 🐍 Test with Python

```bash
# Run test client (uses demo images)
python test_client.py
```

Or write your own:

```python
import requests

# Register
with open('my_face.jpg', 'rb') as f:
    r = requests.post('http://localhost:5000/api/register',
        data={'account_number': '123456', 'pin': '1234'},
        files={'image': f})
    print(r.json())

# Verify
with open('my_face.jpg', 'rb') as f:
    r = requests.post('http://localhost:5000/api/verify',
        data={'account_number': '123456', 'pin': '1234'},
        files={'image': f})
    print(r.json())
```

## ⚙️ MongoDB Setup

### Option 1: MongoDB Atlas (Cloud - Recommended)

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create free cluster
3. Get connection string
4. Add to `.env`: `MONGO_URI=mongodb+srv://user:pass@cluster.mongodb.net/`

### Option 2: Local MongoDB

```bash
# Install MongoDB locally
# Then in .env:
MONGO_URI=mongodb://localhost:27017/
```

## 🔧 Configuration

Edit `.env`:

```bash
# MongoDB
MONGO_URI=your_mongodb_uri_here

# Encryption Key (KEEP SECRET!)
FERNET_KEY=your_generated_key_here

# Optional settings
DB_NAME=atm_2fa
FACE_THRESHOLD=0.6
PORT=5000
DEBUG=False
```

## 📸 Image Requirements

For face recognition to work:

- ✅ Clear, frontal face photo
- ✅ Good lighting
- ✅ Face clearly visible
- ✅ JPG, PNG, GIF, or BMP format
- ✅ Max 16MB file size
- ❌ No sunglasses or masks
- ❌ Not too blurry

## 🐛 Troubleshooting

### "No module named 'face_recognition'"

**Windows**: Install Visual Studio Build Tools
**Linux**: `sudo apt-get install cmake libopenblas-dev liblapack-dev`
**Mac**: `brew install cmake`

Then: `pip install face_recognition`

### "Failed to connect to MongoDB"

- Check `MONGO_URI` in `.env`
- For Atlas: whitelist your IP
- Test connection: `python setup.py`

### "No face detected in image"

- Use real face photos (not drawings)
- Ensure good lighting
- Face should be frontal and clear

## 📚 Next Steps

- See [README.md](README.md) for full documentation
- Check [API endpoints](README.md#-api-endpoints)
- Read [Security best practices](README.md#-security-best-practices)

## 🆘 Need Help?

1. Check README.md
2. Run: `python setup.py` to validate setup
3. Test MongoDB: Use setup.py connection test
4. Check logs when running `python app.py`

---

**Ready to go!** 🎉

