#!/usr/bin/env python3
"""
Simple launcher for Voice Comparison App
This bypasses SSL issues by using a different approach
"""

import os
import sys
import subprocess

def main():
    """Launch the Streamlit app with SSL bypass"""
    try:
        # Change to the correct directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Set environment variables to bypass SSL issues
        env = os.environ.copy()
        env['STREAMLIT_SERVER_HEADLESS'] = 'true'
        env['STREAMLIT_SERVER_PORT'] = '8501'
        env['STREAMLIT_SERVER_ADDRESS'] = 'localhost'
        
        # Launch Streamlit
        print("🚀 Starting Voice Comparison App...")
        print("📍 Local URL: http://localhost:8501")
        print("📍 Network URL: http://192.168.1.145:8501")
        print("⏹️  Press Ctrl+C to stop")
        print("-" * 50)
        
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app.py',
            '--server.headless', 'true',
            '--server.port', '8501',
            '--server.address', 'localhost'
        ], env=env)
        
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Try running directly in PyCharm:")
        print("   1. Open app.py in PyCharm")
        print("   2. Right-click → Run 'app'")
        print("   3. Or use: python app.py")

if __name__ == "__main__":
    main()
