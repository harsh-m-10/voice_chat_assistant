# main.py

import subprocess
import sys
import os

def launch_streamlit():
    ui_path = os.path.join("ui", "streamlit_app.py")
    subprocess.run([sys.executable, "-m", "streamlit", "run", ui_path])

if __name__ == "__main__":
    launch_streamlit()
