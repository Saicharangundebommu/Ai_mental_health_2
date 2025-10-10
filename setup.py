import subprocess
import sys
import os

def install_requirements():
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("\nAll packages installed successfully!")

        print("\nDownloading TextBlob corpora...")
        subprocess.check_call([sys.executable, "-m", "textblob.download_corpora"])

        print("\n" + "="*60)
        print("Setup Complete!")
        print("="*60)
        print("\nNext steps:")
        print("1. Copy .env.example to .env")
        print("2. Add your GOOGLE_API_KEY to .env")
        print("3. Add your NGROK_AUTH_TOKEN to .env (optional)")
        print("4. Run: python run.py")
        print("="*60)

    except subprocess.CalledProcessError as e:
        print(f"\nError installing packages: {e}")
        sys.exit(1)

if __name__ == "__main__":
    install_requirements()
