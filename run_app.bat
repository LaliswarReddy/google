@echo off
echo Starting CL Verification Agent UI...
set PYTHONPATH=%CD%
streamlit run ui/app.py
pause
