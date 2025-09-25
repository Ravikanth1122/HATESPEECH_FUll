# Network Error Fix Guide

## ✅ Backend Status: WORKING
The backend API is running correctly on port 8000 and responding to requests.

## 🔧 Quick Fix Steps

### Step 1: Restart Both Servers
Use the new restart script I created:
```bash
restart_servers.bat
```

### Step 2: Clear Browser Cache
1. Open your browser (Chrome/Firefox/Edge)
2. Press `Ctrl + Shift + Delete`
3. Select "All time" and clear cache
4. Or press `Ctrl + F5` to hard refresh

### Step 3: Check Browser Console
1. Open the application at http://localhost:3000
2. Press `F12` to open Developer Tools
3. Go to "Console" tab
4. Look for any red error messages
5. Go to "Network" tab and try submitting text
6. Check if requests to localhost:8000 are successful

### Step 4: Test Direct API Access
Open a new browser tab and visit:
- http://localhost:8000 (should show API message)
- http://localhost:8000/health (should show health status)

## 🚨 Common Causes & Solutions

### 1. Frontend Not Connected to Backend
**Symptom**: Network Error in browser
**Solution**: 
- Ensure both servers are running
- Check if ports 3000 and 8000 are accessible
- Try different browser

### 2. CORS Issues
**Symptom**: CORS error in console
**Solution**: 
- Backend already has CORS configured
- Restart backend server

### 3. Browser Cache Issues
**Symptom**: Old version of frontend
**Solution**: 
- Clear browser cache (Ctrl+F5)
- Try incognito/private mode

### 4. Port Conflicts
**Symptom**: Servers won't start
**Solution**: 
- Use the restart_servers.bat script
- It will kill existing processes first

## 🔍 Debugging Steps

### Check Server Status:
```bash
# Check if ports are listening
netstat -an | findstr :3000
netstat -an | findstr :8000
```

### Test Backend API:
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test text analysis
curl -X POST http://localhost:8000/analyze_text -H "Content-Type: application/json" -d "{\"text\": \"hello\"}"
```

### Check Frontend:
1. Visit http://localhost:3000
2. Open Developer Tools (F12)
3. Check Console for errors
4. Check Network tab for failed requests

## 📱 Alternative: Use Different Browser
Sometimes the issue is browser-specific:
- Try Chrome instead of Edge
- Try Firefox
- Try incognito/private mode

## 🎯 Expected Behavior After Fix

1. **Home Page**: Beautiful landing page with "Hate Guard" branding
2. **Navigation**: Click "Analyze Text" or "Analyze Audio"
3. **Text Analysis**: Enter text, click "Analyze Text"
4. **Result**: Clean output showing "Hate Speech" or "Not Hate Speech" with confidence

## 🆘 If Still Not Working

1. **Check Windows Firewall**: Ensure ports 3000 and 8000 are allowed
2. **Try Different Ports**: Modify the URLs in App.js if needed
3. **Restart Computer**: Sometimes helps with port conflicts
4. **Check Antivirus**: Some antivirus software blocks local connections

The backend is confirmed working, so the issue is likely frontend-related or browser cache. Try the restart script first!
