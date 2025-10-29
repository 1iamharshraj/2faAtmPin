# 2FA ATM PIN System with Face Recognition

A secure two-factor authentication system for ATM/banking using PIN and face recognition. Built with Flask, MongoDB, and face_recognition library.

## 🔐 Security Features

- **PIN Security**: Hashed with bcrypt (salted, secure)
- **Face Encoding Encryption**: Face embeddings encrypted with Fernet (symmetric encryption)
- **MongoDB Storage**: Secure storage with Atlas TLS/SSL support
- **Face Matching**: Using 128-dimensional face encodings with configurable threshold

## 📋 Features

- **User Registration**: Register users with account number, PIN, and face image
- **User Verification**: Verify users with 2FA (PIN + Face)
- **RESTful API**: Clean Flask API endpoints
- **Detailed Verification**: Step-by-step verification details (account, PIN, face)
- **User Management**: List and delete users

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- MongoDB (Atlas or local)
- cmake and dlib (for face_recognition)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo>
cd 2faAtmPin
```

2. **Install system dependencies (for face_recognition)**

**Windows:**
```bash
# Install Visual Studio Build Tools or Visual Studio with C++ development tools
# Download from: https://visualstudio.microsoft.com/downloads/
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install build-essential cmake
sudo apt-get install libopenblas-dev liblapack-dev
sudo apt-get install libx11-dev libgtk-3-dev
```

**macOS:**
```bash
brew install cmake
```

3. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

5. **Set up environment variables**
```bash
# Copy example env file
cp .env.example .env

# Generate Fernet key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# Edit .env and add:
# - Your MongoDB URI
# - The generated Fernet key
```

6. **Run the API server**
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## 📡 API Endpoints

### Health Check
```
GET /
GET /api/health
```

### Register User
```
POST /api/register
Content-Type: multipart/form-data

Fields:
- account_number: string (6+ digits)
- pin: string (4-6 digits)
- image: file (jpg/png/gif/bmp)

Response:
{
  "success": true,
  "message": "User registered successfully with account number: 123456",
  "account_number": "123456"
}
```

### Verify User
```
POST /api/verify
Content-Type: multipart/form-data

Fields:
- account_number: string
- pin: string
- image: file

Response:
{
  "success": true,
  "verified": true,
  "message": "User 123456 verified successfully",
  "details": {
    "account_verified": true,
    "pin_verified": true,
    "face_verified": true
  }
}
```

### Get All Users
```
GET /api/users

Response:
{
  "success": true,
  "users": [
    {"account_number": "123456"},
    {"account_number": "789012"}
  ],
  "count": 2
}
```

### Check User Exists
```
GET /api/user/<account_number>/exists

Response:
{
  "exists": true,
  "account_number": "123456"
}
```

### Delete User
```
DELETE /api/user/<account_number>

Response:
{
  "success": true,
  "message": "User 123456 deleted successfully"
}
```

### Generate Encryption Key (Development Only)
```
GET /api/generate-key

Response:
{
  "key": "generated_fernet_key_here",
  "warning": "Store this key securely! Never commit it to version control."
}
```

⚠️ **Never expose this endpoint in production!**

## 🧪 Testing with cURL

### Register a user
```bash
curl -X POST http://localhost:5000/api/register \
  -F "account_number=123456" \
  -F "pin=1234" \
  -F "image=@path/to/face_image.jpg"
```

### Verify a user
```bash
curl -X POST http://localhost:5000/api/verify \
  -F "account_number=123456" \
  -F "pin=1234" \
  -F "image=@path/to/face_image.jpg"
```

### Get all users
```bash
curl http://localhost:5000/api/users
```

### Check if user exists
```bash
curl http://localhost:5000/api/user/123456/exists
```

### Delete a user
```bash
curl -X DELETE http://localhost:5000/api/user/123456
```

## 🧪 Testing with Python

```python
import requests

# Register
with open('face_image.jpg', 'rb') as f:
    response = requests.post('http://localhost:5000/api/register', 
        data={
            'account_number': '123456',
            'pin': '1234'
        },
        files={'image': f}
    )
    print(response.json())

# Verify
with open('face_image.jpg', 'rb') as f:
    response = requests.post('http://localhost:5000/api/verify',
        data={
            'account_number': '123456',
            'pin': '1234'
        },
        files={'image': f}
    )
    print(response.json())
```

## 📁 Project Structure

```
2faAtmPin/
├── app.py              # Flask API application
├── utils.py            # Crypto and face recognition utilities
├── db.py               # MongoDB database operations
├── register.py         # User registration logic
├── verify.py           # User verification logic
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (not in git)
├── .env.example        # Environment variables template
└── README.md           # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `MONGO_URI` | MongoDB connection string | - | Yes |
| `DB_NAME` | Database name | `atm_2fa` | No |
| `FERNET_KEY` | Encryption key for face encodings | - | Yes |
| `FACE_THRESHOLD` | Face matching threshold (0.0-1.0) | `0.6` | No |
| `PORT` | API server port | `5000` | No |
| `DEBUG` | Debug mode | `False` | No |

### Face Matching Threshold

The `FACE_THRESHOLD` determines how strict face matching is:

- **Lower values (0.4-0.5)**: Stricter matching, may reject valid users
- **Default (0.6)**: Balanced, recommended for most cases
- **Higher values (0.7-0.8)**: More lenient, may accept similar-looking faces

## 🔒 Security Best Practices

### For Production Deployment:

1. **Use HTTPS**: Always run behind HTTPS/TLS
2. **Secure Keys**: Store `FERNET_KEY` in secure vault (AWS KMS, Azure Key Vault, etc.)
3. **Rate Limiting**: Implement rate limiting on all endpoints
4. **Login Attempts**: Track and limit failed verification attempts
5. **MongoDB Security**:
   - Use MongoDB Atlas with TLS/SSL
   - Enable authentication
   - Use IP whitelist
   - Regular backups
6. **Remove Debug Endpoints**: Remove `/api/generate-key` in production
7. **CORS**: Configure CORS properly for your frontend domain
8. **Logging**: Implement proper logging and monitoring
9. **Image Validation**: Add more strict image validation
10. **Error Messages**: Don't reveal sensitive information in error messages

## 🛠️ Development

### Generate Encryption Key

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

### Run with Debug Mode

```bash
# Set in .env
DEBUG=True

# Or run directly
python app.py
```

## 📝 How It Works

1. **Registration**:
   - User provides: account number, PIN, face image
   - PIN is hashed with bcrypt (salted)
   - Face is processed to extract 128-d encoding
   - Face encoding is encrypted with Fernet
   - All stored in MongoDB

2. **Verification**:
   - User provides: account number, PIN, face image
   - System checks account exists
   - PIN verified against bcrypt hash
   - Face encoding extracted from new image
   - Stored encoding decrypted
   - Euclidean distance calculated between encodings
   - Verified if distance ≤ threshold (default 0.6)

## 🐛 Troubleshooting

### Face Recognition Installation Issues

**Windows:**
- Install Visual Studio Build Tools with C++ support
- Make sure cmake is in PATH

**Linux:**
- Install dlib dependencies: `sudo apt-get install libopenblas-dev liblapack-dev`

**All Platforms:**
- Try installing dlib separately first: `pip install dlib`
- Then: `pip install face-recognition`

### MongoDB Connection Issues

- Check MongoDB URI format
- Ensure IP is whitelisted in Atlas
- Verify network connectivity
- Check credentials

### Face Detection Issues

- Ensure good lighting in images
- Face should be clearly visible and frontal
- Supported formats: JPG, PNG, GIF, BMP
- Image should not be too large (max 16MB)

## 📊 Performance

- Face encoding extraction: ~1-2 seconds per image
- Face comparison: <10ms
- PIN verification: ~100ms (bcrypt)
- Database operations: <50ms (depends on network)

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is provided as-is for educational and commercial use.

## ⚠️ Disclaimer

This is a reference implementation. For production use:
- Conduct security audit
- Implement additional security measures
- Follow your organization's security policies
- Consider compliance requirements (GDPR, PCI-DSS, etc.)

## 🙏 Acknowledgments

- [face_recognition](https://github.com/ageitgey/face_recognition) by Adam Geitgey
- [Flask](https://flask.palletsprojects.com/)
- [PyMongo](https://pymongo.readthedocs.io/)
- [cryptography](https://cryptography.io/)

---

**Made with ❤️ for secure authentication**

