"""
Setup script for Automatic Attendance System
This script helps users set up the project and install dependencies.
"""

import subprocess
import sys
import os
import platform

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    else:
        print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
        return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    try:
        # Install requirements
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Make sure you have pip installed")
        print("2. Try upgrading pip: python -m pip install --upgrade pip")
        print("3. On Windows, you might need Visual Studio Build Tools for face_recognition")
        print("4. Try using conda instead: conda install -c conda-forge dlib")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating project directories...")
    
    directories = ['known_faces']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"ℹ️ Directory already exists: {directory}")

def check_camera():
    """Check if camera is available"""
    print("\n📷 Checking camera availability...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera is available")
            cap.release()
            return True
        else:
            print("⚠️ Camera not detected. You may need to connect a camera.")
            return False
    except ImportError:
        print("⚠️ OpenCV not installed. Camera check skipped.")
        return False
    except Exception as e:
        print(f"⚠️ Camera check failed: {e}")
        return False

def run_demo_setup():
    """Run demo data setup"""
    print("\n🎯 Setting up demo data...")
    
    try:
        import demo_data
        demo_data.main()
        return True
    except Exception as e:
        print(f"⚠️ Demo setup failed: {e}")
        print("You can run demo_data.py manually later.")
        return False

def main():
    """Main setup function"""
    print("🚀 Automatic Attendance System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Create directories
    create_directories()
    
    # Check camera
    check_camera()
    
    # Setup demo data
    demo_choice = input("\n🤔 Would you like to set up demo data? (y/n): ").lower().strip()
    if demo_choice in ['y', 'yes']:
        run_demo_setup()
    
    print("\n🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Add face images to the 'known_faces' directory")
    print("2. Run the application: streamlit run app.py")
    print("3. Open your browser to http://localhost:8501")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
