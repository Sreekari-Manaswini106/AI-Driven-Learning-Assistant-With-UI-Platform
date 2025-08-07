@echo off
title 🚀 AI Learning Platform - Starting Services...

echo 🌐 Starting FastAPI backend (AI Learning Platform) on port 8080...
start cmd /k "uvicorn dashboard_server:app --reload --port 8080"

timeout /t 2 >nul

echo 🎯 Launching Streamlit frontend (AI Learning Platform)...
start cmd /k "streamlit run run.py"

echo ✅ All AI Learning Platform services launched successfully!
pause
