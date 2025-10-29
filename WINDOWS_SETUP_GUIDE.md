# Windows Setup Guide - 2FA ATM PIN System

## ⚠️ Windows-Specific Requirements

The `face_recognition` library requires additional tools on Windows to compile the `dlib` dependency.

---

## 🛠️ Step-by-Step Installation

### Step 1: Install CMake

1. **Download CMake:**
   - Visit: https://cmake.org/download/
   - Download: "Windows x64 Installer" (latest version)
   - File name example: `cmake-3.29.0-windows-x86_64.msi`

2. **Install CMake:**
   - Run the downloaded installer
   - ⚠️ **IMPORTANT**: During installation, select:
     - ✅ "Add CMake to the system PATH for all users" 
     - OR "Add CMake to the system PATH for current user"

3. **Verify Installation:**
   ```cmd
   cmake --version
   ```
   You should see something like: `cmake version 3.29.0`

### Step 2: Install Visual Studio Build Tools

1. **Download Build Tools:**
   - Visit: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Click "Download Build Tools"

2. **Install Build Tools:**
   - Run the installer
   - In the installer, select:
     - ✅ **"Desktop development with C++"**
   - This will install:
     - MSVC compiler
     - Windows SDK
     - C++ CMake tools

3. **Wait for Installation:**
   - This may take 10-20 minutes
   - Requires ~5GB of disk space

### Step 3: Restart Terminal

⚠️ **Important**: Close and reopen your terminal/PowerShell/Command Prompt after installing CMake and Build Tools.

### Step 4: Create Virtual Environment & Install Requirements

**Option A: Use the batch script (Easiest)**
```cmd
install_requirements.bat
```

**Option B: Manual installation**
```cmd
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install requirements (this will take 5-10 minutes)
pip install -r requirements.txt
```

---

## 🚀 Alternative: Using Pre-built Wheels (Faster)

If you want to avoid compiling, you can install pre-built packages:

### Option 1: Install dlib Pre-built Wheel

1. **Download pre-built dlib wheel:**
   - Visit: https://github.com/z-mahmud22/Dlib_Windows_Python3.x
   - Download the appropriate wheel for Python 3.12 (or your version)
   - Example: `dlib-19.24.1-cp312-cp312-win_amd64.whl`

2. **Install the wheel:**
   ```cmd
   venv\Scripts\activate
   pip install path\to\dlib-19.24.1-cp312-cp312-win_amd64.whl
   pip install -r requirements.txt
   ```

### Option 2: Use Conda (Alternative Environment)

If you have Anaconda or Miniconda:

```cmd
# Create conda environment
conda create -n atm2fa python=3.10

# Activate it
conda activate atm2fa

# Install dlib from conda-forge
conda install -c conda-forge dlib

# Install other requirements
pip install Flask flask-cors pymongo bcrypt cryptography face-recognition Pillow python-dotenv dnspython
```

---

## 🐛 Troubleshooting

### Issue: "CMake is not installed"

**Solution:**
- Make sure CMake is in your PATH
- Open new terminal after CMake installation
- Test: `cmake --version`

### Issue: "error: Microsoft Visual C++ 14.0 or greater is required"

**Solution:**
- Install Visual Studio Build Tools (Step 2 above)
- Make sure "Desktop development with C++" is selected
- Restart terminal after installation

### Issue: "ImportError: DLL load failed"

**Solution:**
- Install Visual C++ Redistributable:
  - Download: https://aka.ms/vs/17/release/vc_redist.x64.exe
  - Run the installer

### Issue: Installation is very slow

**Why:**
- `dlib` compilation can take 5-10 minutes
- `face-recognition-models` is 100MB+ download
- This is normal on first install

**Solution:**
- Be patient and let it complete
- Don't interrupt the installation
- Ensure stable internet connection

### Issue: "pip is not recognized"

**Solution:**
```cmd
python -m pip install -r requirements.txt
```

---

## ✅ Verify Installation

After installation completes, verify everything works:

```cmd
# Activate virtual environment
venv\Scripts\activate

# Test imports
python -c "import face_recognition; print('✓ face_recognition installed')"
python -c "import flask; print('✓ Flask installed')"
python -c "import pymongo; print('✓ pymongo installed')"
python -c "import bcrypt; print('✓ bcrypt installed')"
python -c "import cryptography; print('✓ cryptography installed')"
```

If all imports succeed, you're ready to go! 🎉

---

## 📦 System Requirements

- **Windows**: 10 or 11 (64-bit)
- **Python**: 3.8 - 3.12 (3.12 recommended)
- **RAM**: 4GB minimum
- **Disk Space**: 2GB free (for tools + dependencies)
- **Internet**: Required for downloading packages

---

## 🚀 Next Steps

Once installation is complete:

1. **Setup Configuration:**
   ```cmd
   python setup.py
   ```

2. **Run the API Server:**
   ```cmd
   python app.py
   ```

3. **Test the API:**
   - Open `demo.html` in your browser
   - Or run: `python test_client.py`

---

## 💡 Tips for Windows Users

1. **Use PowerShell or CMD (not Git Bash)**
   - Git Bash may have issues with Python virtual environments

2. **Run as Administrator (if needed)**
   - Right-click PowerShell/CMD → "Run as administrator"
   - Only needed if you get permission errors

3. **Antivirus Software**
   - May slow down installation
   - Consider temporarily disabling during pip install

4. **Windows Defender**
   - May scan each downloaded package
   - This is normal and safe

---

## 📞 Still Having Issues?

1. **Check Python version:**
   ```cmd
   python --version
   ```
   Should be 3.8 or higher

2. **Check pip version:**
   ```cmd
   pip --version
   ```

3. **Try Python from Microsoft Store:**
   - If having issues, uninstall Python
   - Install from: Microsoft Store → Search "Python 3.12"

4. **Clean install:**
   ```cmd
   # Delete venv folder
   rmdir /s /q venv
   
   # Start fresh
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

---

## 🎯 Quick Command Reference

```cmd
# Create venv
python -m venv venv

# Activate venv (PowerShell)
venv\Scripts\Activate.ps1

# Activate venv (CMD)
venv\Scripts\activate.bat

# Deactivate venv
deactivate

# Install requirements
pip install -r requirements.txt

# Run setup
python setup.py

# Run server
python app.py

# Run tests
python test_client.py
```

---

**Good luck! 🚀**

For more help, see [README.md](README.md) or [START_HERE.md](START_HERE.md)

