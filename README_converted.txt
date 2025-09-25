Converted Streamlit -> React + FastAPI
Files created under: /mnt/data/attendance_react_migration

Frontend (React)
----------------
Folder: frontend
Commands (node & npm must be installed):
1. cd frontend
2. npm install
3. npm start
This runs the React dev server at http://localhost:3000

Backend (FastAPI)
-----------------
Folder: backend
Commands (python >=3.9 recommended):
1. cd backend
2. python -m venv .venv
3. source .venv/bin/activate   (Linux/macOS) or .\.venv\Scripts\activate (Windows PowerShell)
4. pip install -r requirements.txt
5. uvicorn main:app --reload --host 0.0.0.0 --port 8000

Notes
-----
- The backend tries to load large models (transformers & whisper). That will take time and significant memory (several GB).
- If you prefer not to load the heavy models, comment out the model loading lines in backend/main.py.
- The frontend expects backend at http://localhost:8000
- I converted the Streamlit UI into a minimal React app that uploads text or audio and shows JSON results returned by the backend.