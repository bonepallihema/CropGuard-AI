@echo off
title CropGuard AI Launcher
echo ==================================================
echo 🌱 Starting CropGuard AI Streamlit Dashboard...
echo ==================================================
python -m streamlit run app.py --browser.gatherUsageStats=false
pause
