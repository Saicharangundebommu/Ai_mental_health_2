import os
import sys
import subprocess



def check_environment():
    if not os.getenv('GOOGLE_API_KEY'):
        print("WARNING: GOOGLE_API_KEY not found in .env file")
        print("The chatbot will not work without it.")
        print("\nTo get your API key:")
        print("1. Visit: https://makersuite.google.com/app/apikey")
        print("2. Create an API key")
        print("3. Add it to your .env file as GOOGLE_API_KEY=your_key_here\n")

        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(0)

def run_streamlit():
    print("Starting Mental Health Companion Chatbot...")
    print("The app will open in your browser.\n")

    try:
        subprocess.run([
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.headless=true"
        ])
    except KeyboardInterrupt:
        print("\nShutting down...")
        sys.exit(0)

def run_with_ngrok():
    from pyngrok import ngrok, conf

    ngrok_token = "339TFfWosIeFNOVDDPiY6B5RaCg_4dCsZVZtxzf1CiPdLFEAX"
    if ngrok_token:
        conf.get_default().auth_token = ngrok_token

    port = 8501
    public_url = ngrok.connect(port, bind_tls=True)
    print(f"\nPublic URL: {public_url}")
    print("Share this URL to make your app accessible from anywhere!\n")

    try:
        subprocess.run([
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.port", str(port),
            "--server.headless=true"
        ])
    except KeyboardInterrupt:
        print("\nShutting down...")
        ngrok.disconnect(public_url)
        sys.exit(0)

if __name__ == "__main__":
    check_environment()

    print("Choose an option:")
    print("1. Run locally")
    print("2. Run with ngrok (public URL)")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "2":
        run_with_ngrok()
    else:
        run_streamlit()
