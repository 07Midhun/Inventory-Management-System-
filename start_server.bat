@echo off
cd /d "C:\MIDHUN\CLOUD_COMPUTING\Cloud-Based Inventory Management System"
set PYTHONPATH=
set PYTHONHOME=
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause