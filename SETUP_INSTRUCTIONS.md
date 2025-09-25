# Hate Speech Detection Application

## Issues Fixed

The network error you were experiencing was caused by several issues:

1. **Duplicate FastAPI app initialization** in `backend/main.py`
2. **Missing error handling** in the frontend
3. **Poor user experience** with no loading states or error messages

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the backend server:
   ```bash
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the frontend server:
   ```bash
   npm start
   ```

### Quick Start (Windows)
Use the provided batch file to start both servers:
```bash
start_servers.bat
```

## What Was Fixed

### Backend (`backend/main.py`)
- ✅ Removed duplicate FastAPI app initialization
- ✅ Added proper error handling for both text and audio endpoints
- ✅ Added root and health check endpoints
- ✅ Improved CORS configuration
- ✅ Added input validation

### Frontend (`frontend/src/App.js`)
- ✅ Added comprehensive error handling with try-catch blocks
- ✅ Added loading states for better UX
- ✅ Added input validation (empty text/file checks)
- ✅ Improved UI with better styling and error display
- ✅ Added disabled states for buttons during loading

## Testing the Application

1. **Text Analysis**: Enter text in the textarea and click "Analyze Text"
2. **Audio Analysis**: Upload an audio file and click "Analyze Audio"

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /analyze_text` - Analyze text for hate speech
- `POST /analyze_audio` - Analyze audio file for hate speech

## Troubleshooting

If you still encounter issues:

1. **Check if backend is running**: Visit http://localhost:8000 in your browser
2. **Check if frontend is running**: Visit http://localhost:3000 in your browser
3. **Check console logs**: Open browser developer tools for detailed error messages
4. **Verify dependencies**: Ensure all Python and Node.js packages are installed

The application should now work without the network errors you were experiencing!

