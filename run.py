import sys
import subprocess
import webbrowser
import time

def main():
    print("==================================================")
    print("🌱 Launching CropGuard AI Streamlit Dashboard...")
    print("==================================================")
    
    url = "http://localhost:8501"
    cmd = [
        sys.executable, "-m", "streamlit", "run", "app.py",
        "--server.port=8501",
        "--browser.gatherUsageStats=false"
    ]
    
    # Open browser after 2 seconds delay
    print(f"Opening web browser at: {url}")
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Browser launch notice: {e}")

    subprocess.run(cmd)

if __name__ == "__main__":
    main()
