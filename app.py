"""
Flask API for 2FA ATM PIN system with face recognition.
"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
import tempfile

from db import get_db
from register import register_user_from_bytes
from verify import verify_user_from_bytes
from utils import generate_fernet_key

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# Get configuration from environment
MONGO_URI = os.getenv('MONGO_URI')
DB_NAME = os.getenv('DB_NAME', 'atm_2fa')
FERNET_KEY = os.getenv('FERNET_KEY')
FACE_THRESHOLD = float(os.getenv('FACE_THRESHOLD', '0.6'))

# Validate required configuration
if not MONGO_URI:
    raise ValueError("MONGO_URI environment variable is required")
if not FERNET_KEY:
    raise ValueError("FERNET_KEY environment variable is required")

# Initialize database
db = get_db(MONGO_URI, DB_NAME)
if db is None:
    raise RuntimeError("Failed to connect to database")


def allowed_file(filename: str) -> bool:
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def validate_request_data(data: dict, required_fields: list) -> tuple[bool, str]:
    """Validate that required fields are present in request data."""
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"Missing required field: {field}"
    return True, ""


@app.route('/', methods=['GET'])
def index():
    """Health check endpoint."""
    return jsonify({
        'status': 'running',
        'service': '2FA ATM PIN System',
        'version': '1.0.0'
    })


@app.route('/api/health', methods=['GET'])
def health():
    """Detailed health check."""
    db_status = 'connected' if db and db.client else 'disconnected'
    
    return jsonify({
        'status': 'healthy',
        'database': db_status,
        'encryption': 'enabled'
    })


@app.route('/api/register', methods=['POST'])
def register():
    """
    Register a new user.
    
    Request (multipart/form-data):
        - account_number: str (required)
        - pin: str (required, 4-6 digits)
        - image: file (required, jpg/png/etc.)
    
    Response:
        {
            "success": bool,
            "message": str,
            "account_number": str (if successful)
        }
    """
    try:
        # Validate form data
        account_number = request.form.get('account_number')
        pin = request.form.get('pin')
        
        if not account_number:
            return jsonify({
                'success': False,
                'message': 'Missing required field: account_number'
            }), 400
        
        if not pin:
            return jsonify({
                'success': False,
                'message': 'Missing required field: pin'
            }), 400
        
        # Validate image file
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'message': 'Missing required field: image'
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'message': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'success': False,
                'message': f'Invalid file type. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Read image bytes
        image_bytes = file.read()
        
        if len(image_bytes) == 0:
            return jsonify({
                'success': False,
                'message': 'Empty image file'
            }), 400
        
        # Register user
        result = register_user_from_bytes(
            db=db,
            account_number=account_number,
            pin=pin,
            image_bytes=image_bytes,
            fernet_key=FERNET_KEY
        )
        
        status_code = 201 if result['success'] else 400
        return jsonify(result), status_code
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/verify', methods=['POST'])
def verify():
    """
    Verify a user.
    
    Request (multipart/form-data):
        - account_number: str (required)
        - pin: str (required, 4-6 digits)
        - image: file (required, jpg/png/etc.)
    
    Response:
        {
            "success": bool,
            "verified": bool,
            "message": str,
            "details": {
                "account_verified": bool,
                "pin_verified": bool,
                "face_verified": bool
            }
        }
    """
    try:
        # Validate form data
        account_number = request.form.get('account_number')
        pin = request.form.get('pin')
        
        if not account_number:
            return jsonify({
                'success': False,
                'verified': False,
                'message': 'Missing required field: account_number'
            }), 400
        
        if not pin:
            return jsonify({
                'success': False,
                'verified': False,
                'message': 'Missing required field: pin'
            }), 400
        
        # Validate image file
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'verified': False,
                'message': 'Missing required field: image'
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'verified': False,
                'message': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'success': False,
                'verified': False,
                'message': f'Invalid file type. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Read image bytes
        image_bytes = file.read()
        
        if len(image_bytes) == 0:
            return jsonify({
                'success': False,
                'verified': False,
                'message': 'Empty image file'
            }), 400
        
        # Verify user
        result = verify_user_from_bytes(
            db=db,
            account_number=account_number,
            pin=pin,
            image_bytes=image_bytes,
            fernet_key=FERNET_KEY,
            face_threshold=FACE_THRESHOLD
        )
        
        status_code = 200 if result['success'] else 400
        return jsonify(result), status_code
    
    except Exception as e:
        return jsonify({
            'success': False,
            'verified': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/users', methods=['GET'])
def get_users():
    """
    Get all registered users (account numbers only).
    
    Response:
        {
            "success": bool,
            "users": [{"account_number": str}, ...],
            "count": int
        }
    """
    try:
        users = db.get_all_users()
        return jsonify({
            'success': True,
            'users': users,
            'count': len(users)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/user/<account_number>', methods=['DELETE'])
def delete_user(account_number: str):
    """
    Delete a user.
    
    Parameters:
        account_number: Account number to delete
    
    Response:
        {
            "success": bool,
            "message": str
        }
    """
    try:
        success, message = db.delete_user(account_number)
        status_code = 200 if success else 404
        return jsonify({
            'success': success,
            'message': message
        }), status_code
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500


@app.route('/api/user/<account_number>/exists', methods=['GET'])
def check_user_exists(account_number: str):
    """
    Check if a user exists.
    
    Parameters:
        account_number: Account number to check
    
    Response:
        {
            "exists": bool,
            "account_number": str
        }
    """
    try:
        exists = db.user_exists(account_number)
        return jsonify({
            'exists': exists,
            'account_number': account_number
        })
    except Exception as e:
        return jsonify({
            'error': f'Server error: {str(e)}'
        }), 500


@app.route('/api/generate-key', methods=['GET'])
def generate_key():
    """
    Generate a new Fernet encryption key.
    
    ⚠️ WARNING: This is for setup/development only. 
    Never expose this endpoint in production!
    
    Response:
        {
            "key": str
        }
    """
    key = generate_fernet_key()
    return jsonify({
        'key': key,
        'warning': 'Store this key securely! Never commit it to version control.'
    })


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error."""
    return jsonify({
        'success': False,
        'message': 'File too large. Maximum size is 16MB.'
    }), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Get port from environment or use default
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    print(f"\n{'='*60}")
    print(f"🚀 2FA ATM PIN System API Starting...")
    print(f"{'='*60}")
    print(f"📡 Server: http://localhost:{port}")
    print(f"🗄️  Database: {DB_NAME}")
    print(f"🔐 Encryption: Enabled")
    print(f"🎯 Face Threshold: {FACE_THRESHOLD}")
    print(f"{'='*60}\n")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

