# API Examples

Complete examples for using the 2FA ATM PIN System API.

## Base URL

```
http://localhost:5000
```

## Headers

```
Content-Type: multipart/form-data
```

---

## 1. Health Check

### Request
```bash
curl http://localhost:5000/api/health
```

### Response
```json
{
  "status": "healthy",
  "database": "connected",
  "encryption": "enabled"
}
```

---

## 2. Register User

### cURL Example
```bash
curl -X POST http://localhost:5000/api/register \
  -F "account_number=123456789" \
  -F "pin=1234" \
  -F "image=@/path/to/face_photo.jpg"
```

### Python Example
```python
import requests

url = "http://localhost:5000/api/register"

data = {
    'account_number': '123456789',
    'pin': '1234'
}

with open('face_photo.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post(url, data=data, files=files)

print(response.json())
```

### JavaScript Example (Browser)
```javascript
const formData = new FormData();
formData.append('account_number', '123456789');
formData.append('pin', '1234');
formData.append('image', fileInput.files[0]);

fetch('http://localhost:5000/api/register', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => console.log(data))
.catch(error => console.error('Error:', error));
```

### Node.js Example
```javascript
const FormData = require('form-data');
const fs = require('fs');
const axios = require('axios');

const form = new FormData();
form.append('account_number', '123456789');
form.append('pin', '1234');
form.append('image', fs.createReadStream('face_photo.jpg'));

axios.post('http://localhost:5000/api/register', form, {
  headers: form.getHeaders()
})
.then(response => console.log(response.data))
.catch(error => console.error(error));
```

### Success Response
```json
{
  "success": true,
  "message": "User registered successfully with account number: 123456789",
  "account_number": "123456789"
}
```

### Error Response
```json
{
  "success": false,
  "message": "Account number 123456789 already exists"
}
```

---

## 3. Verify User

### cURL Example
```bash
curl -X POST http://localhost:5000/api/verify \
  -F "account_number=123456789" \
  -F "pin=1234" \
  -F "image=@/path/to/face_photo.jpg"
```

### Python Example
```python
import requests

url = "http://localhost:5000/api/verify"

data = {
    'account_number': '123456789',
    'pin': '1234'
}

with open('face_photo.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post(url, data=data, files=files)

result = response.json()
print(f"Verified: {result['verified']}")
print(f"Message: {result['message']}")
print(f"Details: {result['details']}")
```

### Success Response (Verified)
```json
{
  "success": true,
  "verified": true,
  "message": "User 123456789 verified successfully",
  "details": {
    "account_verified": true,
    "pin_verified": true,
    "face_verified": true
  }
}
```

### Failure Response (Wrong PIN)
```json
{
  "success": true,
  "verified": false,
  "message": "Invalid PIN",
  "details": {
    "account_verified": true,
    "pin_verified": false,
    "face_verified": false
  }
}
```

### Failure Response (Wrong Face)
```json
{
  "success": true,
  "verified": false,
  "message": "Face does not match",
  "details": {
    "account_verified": true,
    "pin_verified": true,
    "face_verified": false
  }
}
```

---

## 4. Get All Users

### cURL Example
```bash
curl http://localhost:5000/api/users
```

### Python Example
```python
import requests

response = requests.get('http://localhost:5000/api/users')
result = response.json()

print(f"Total users: {result['count']}")
for user in result['users']:
    print(f"  - {user['account_number']}")
```

### Response
```json
{
  "success": true,
  "users": [
    {"account_number": "123456789"},
    {"account_number": "987654321"}
  ],
  "count": 2
}
```

---

## 5. Check User Exists

### cURL Example
```bash
curl http://localhost:5000/api/user/123456789/exists
```

### Python Example
```python
import requests

account_number = "123456789"
response = requests.get(f'http://localhost:5000/api/user/{account_number}/exists')
result = response.json()

print(f"User {account_number} exists: {result['exists']}")
```

### Response
```json
{
  "exists": true,
  "account_number": "123456789"
}
```

---

## 6. Delete User

### cURL Example
```bash
curl -X DELETE http://localhost:5000/api/user/123456789
```

### Python Example
```python
import requests

account_number = "123456789"
response = requests.delete(f'http://localhost:5000/api/user/{account_number}')
result = response.json()

print(result['message'])
```

### Success Response
```json
{
  "success": true,
  "message": "User 123456789 deleted successfully"
}
```

### Error Response
```json
{
  "success": false,
  "message": "User 123456789 not found"
}
```

---

## 7. Generate Encryption Key (Development Only)

⚠️ **Warning**: Remove this endpoint in production!

### cURL Example
```bash
curl http://localhost:5000/api/generate-key
```

### Response
```json
{
  "key": "xJd8F3k9L2mN5pQ7rT0uV3wX6yZ9bC2eF5gH8jK1lN4=",
  "warning": "Store this key securely! Never commit it to version control."
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "success": false,
  "message": "Missing required field: account_number"
}
```

### 404 Not Found
```json
{
  "success": false,
  "message": "Endpoint not found"
}
```

### 413 Payload Too Large
```json
{
  "success": false,
  "message": "File too large. Maximum size is 16MB."
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "message": "Server error: [error details]"
}
```

---

## Complete Workflow Example

### Python Complete Example
```python
import requests

API_BASE = "http://localhost:5000"

# 1. Register a user
print("Registering user...")
with open('my_face.jpg', 'rb') as f:
    response = requests.post(
        f"{API_BASE}/api/register",
        data={'account_number': '123456789', 'pin': '1234'},
        files={'image': f}
    )
    print(response.json())

# 2. Verify the user
print("\nVerifying user...")
with open('my_face.jpg', 'rb') as f:
    response = requests.post(
        f"{API_BASE}/api/verify",
        data={'account_number': '123456789', 'pin': '1234'},
        files={'image': f}
    )
    result = response.json()
    print(f"Verified: {result['verified']}")

# 3. List all users
print("\nListing users...")
response = requests.get(f"{API_BASE}/api/users")
print(response.json())

# 4. Delete the user
print("\nDeleting user...")
response = requests.delete(f"{API_BASE}/api/user/123456789")
print(response.json())
```

---

## Postman Collection

Import this JSON into Postman:

```json
{
  "info": {
    "name": "2FA ATM PIN System",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/api/health",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "health"]
        }
      }
    },
    {
      "name": "Register User",
      "request": {
        "method": "POST",
        "header": [],
        "body": {
          "mode": "formdata",
          "formdata": [
            {"key": "account_number", "value": "123456789", "type": "text"},
            {"key": "pin", "value": "1234", "type": "text"},
            {"key": "image", "type": "file", "src": ""}
          ]
        },
        "url": {
          "raw": "http://localhost:5000/api/register",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "register"]
        }
      }
    },
    {
      "name": "Verify User",
      "request": {
        "method": "POST",
        "header": [],
        "body": {
          "mode": "formdata",
          "formdata": [
            {"key": "account_number", "value": "123456789", "type": "text"},
            {"key": "pin", "value": "1234", "type": "text"},
            {"key": "image", "type": "file", "src": ""}
          ]
        },
        "url": {
          "raw": "http://localhost:5000/api/verify",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "verify"]
        }
      }
    },
    {
      "name": "Get All Users",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/api/users",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "users"]
        }
      }
    },
    {
      "name": "Check User Exists",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/api/user/123456789/exists",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "user", "123456789", "exists"]
        }
      }
    },
    {
      "name": "Delete User",
      "request": {
        "method": "DELETE",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/api/user/123456789",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["api", "user", "123456789"]
        }
      }
    }
  ]
}
```

---

## Testing Tips

1. **Use Real Face Photos**: The face_recognition library requires actual photographs
2. **Good Lighting**: Ensure faces are well-lit and clearly visible
3. **Frontal View**: Face should be facing the camera
4. **No Obstructions**: Remove sunglasses, masks, or other obstructions
5. **Same Person**: Use the same person's photo for registration and verification tests
6. **File Size**: Keep images under 16MB
7. **Supported Formats**: JPG, PNG, GIF, BMP

---

## Rate Limiting (Production Recommendation)

For production, implement rate limiting:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["100 per hour"]
)

@app.route('/api/register', methods=['POST'])
@limiter.limit("10 per hour")
def register():
    # ... existing code
```

---

For more information, see [README.md](README.md)

