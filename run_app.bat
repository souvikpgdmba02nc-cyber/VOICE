@echo off
echo Starting Voice Comparison App...
cd /d "%~dp0"
python -m streamlit run app.py --server.port 8501
pause
