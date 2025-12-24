@echo off
echo Running Orchestrator (Console Mode)...
set PYTHONPATH=%CD%
python agents/orchestrator.py
pause
