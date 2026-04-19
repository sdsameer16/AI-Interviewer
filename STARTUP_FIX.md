# 🚀 STARTUP GUIDE - Advanced AI Interview System

## ⚠️ Current Status

**Issue:** Backend not responding to frontend requests (ERR_CONNECTION_REFUSED)

**Why:** Backend process needs to be running in a persistent terminal session

---

## 🔧 Fix: Start Backend Properly

### ✅ Step 1: Open PowerShell Terminal (Windows)

Press `Ctrl + ~` in VS Code to open integrated terminal, or use PowerShell.

### ✅ Step 2: Navigate to Backend Directory

```powershell
cd d:\AI_interviewer
```

### ✅ Step 3: Start Backend Server

```powershell
python -m uvicorn backend.main:app --reload --host 0.0.0.0
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

> **IMPORTANT:** Keep this terminal window OPEN and running. Do not close it.

---

## 🌐 Step 4: Open Another Terminal (Frontend)

Click the **+** icon in VS Code terminal panel or press `Ctrl + Shift + ~` again

```powershell
cd d:\AI_interviewer\frontend
npm run dev
```

**Expected Output:**
```
VITE v5.4.21 ready in 3118 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

> **IMPORTANT:** Keep this terminal window OPEN and running. Do not close it.

---

## ✅ Step 5: Open Application in Browser

**Go to:** http://localhost:5173

You should now see the AI Interview application!

---

## 🧪 Step 6: Test Backend Connection

### Option A: Using curl (PowerShell)

Open a **THIRD** terminal and run:

```powershell
curl -X GET http://localhost:8000/health
```

**Expected Output:**
```json
{"status":"healthy","models_loaded":true}
```

### Option B: Using Browser

Visit: http://localhost:8000/docs

You'll see the **Swagger API documentation** with all endpoints

---

## 🎯 Test Advanced Interview Endpoints

### Test 1: Start Interview

```powershell
$body = @{
    role = "Backend Engineer"
    difficulty = "medium"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/interview/start" `
  -Method POST `
  -Body $body `
  -Headers @{"Content-Type"="application/json"}
```

### Test 2: Advanced Evaluation

```powershell
$body = @{
    answer = "I implemented a microservice architecture that improved performance by 40%. I used Docker for containerization and Kubernetes for orchestration."
    question = "Tell me about a technical project you led"
    role = "Backend Engineer"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/interview/evaluate-advanced" `
  -Method POST `
  -Body $body `
  -Headers @{"Content-Type"="application/json"} | ConvertTo-Json
```

---

## 🐛 Troubleshooting Connection Issues

### Problem 1: ERR_CONNECTION_REFUSED

**Cause:** Backend not running

**Solution:**
1. Make sure backend terminal is still open
2. Backend started without error message
3. Try refreshing frontend (F5)

### Problem 2: Backend shows "Address already in use"

**Cause:** Another process using port 8000

**Solution:**
```powershell
# Find process using port 8000
Get-NetTCPConnection -LocalPort 8000

# Kill the process (replace PID with actual ID)
Stop-Process -Id <PID> -Force

# Then restart backend
python -m uvicorn backend.main:app --reload
```

### Problem 3: Frontend not loading

**Cause:** Frontend server not running

**Solution:**
1. Go to frontend directory: `cd d:\AI_interviewer\frontend`
2. Install dependencies if needed: `npm install`
3. Start dev server: `npm run dev`
4. Visit http://localhost:5173

### Problem 4: Port 5173 already in use

**Solution:**
```powershell
# Find process using port 5173
Get-NetTCPConnection -LocalPort 5173

# Kill the process
Stop-Process -Id <PID> -Force

# Restart frontend
npm run dev
```

---

## 📊 Complete Terminal Setup

**You need 2 terminals running simultaneously:**

```
┌─────────────────────────────────────────────────────────────────┐
│ TERMINAL 1: BACKEND                                             │
│ d:\AI_interviewer>                                              │
│ $ python -m uvicorn backend.main:app --reload                  │
│ INFO:     Uvicorn running on http://0.0.0.0:8000                │
│ ✅ RUNNING - DO NOT CLOSE                                       │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TERMINAL 2: FRONTEND                                            │
│ d:\AI_interviewer\frontend>                                     │
│ $ npm run dev                                                   │
│ VITE v5.4.21 ready in 3118 ms, Local: http://localhost:5173/   │
│ ✅ RUNNING - DO NOT CLOSE                                       │
└─────────────────────────────────────────────────────────────────┘

         ↓ Now open browser ↓
    http://localhost:5173
```

---

## 🎯 Complete Feature Test

Once both servers are running:

1. **Fill Interview Form**
   - Student Name: Any name
   - Interest: Your interest
   - Current Role: Backend Engineer
   - Experience: 5 years

2. **Click "Start Interview"**
   - Should display first question
   - Wait for questions to load

3. **Answer Question**
   - Type a thoughtful answer (min 20 characters)
   - Example: "I built a distributed system..."

4. **Click "Submit Answer"**
   - Should show advanced evaluation with:
     - ✓ Overall score
     - ✓ Communication score
     - ✓ Technical depth
     - ✓ Plagiarism score
     - ✓ AI detection
     - ✓ Detailed feedback
     - ✓ Recommendations

5. **View Results**
   - All 7 advanced metrics displayed
   - Avatar video generation option (if enabled)
   - Next question available

---

## 📝 Quick Commands Reference

**Start Backend:**
```powershell
cd d:\AI_interviewer && python -m uvicorn backend.main:app --reload
```

**Start Frontend:**
```powershell
cd d:\AI_interviewer\frontend && npm run dev
```

**Check Backend Health:**
```powershell
curl http://localhost:8000/health
```

**View API Docs:**
Visit: http://localhost:8000/docs

**Kill Process on Port:**
```powershell
Get-NetTCPConnection -LocalPort <PORT> | Stop-Process -Force
```

---

## 🎉 Success Checklist

- [x] Backend started on http://0.0.0.0:8000
- [x] Frontend started on http://localhost:5173
- [x] Browser opens http://localhost:5173
- [x] Health check returns {"status":"healthy","models_loaded":true}
- [x] Swagger docs visible at http://localhost:8000/docs
- [x] Can submit interview form
- [x] Can receive advanced evaluation
- [x] All 7 metrics calculated and displayed

---

## 🚀 Next Steps

After confirming everything works:

1. **Update Frontend Components** to display advanced metrics
2. **Create Frontend Videos Display** for avatar feedback
3. **Add Real-time Voice Input** capability
4. **Install Full ML Models** (SadTalker, Wav2Lip)
5. **Deploy to Production**

---

**Need Help?** Check logs in:
- Backend console output
- Browser DevTools (F12)
- http://localhost:8000/docs for API testing

