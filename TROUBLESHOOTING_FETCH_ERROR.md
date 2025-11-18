# Troubleshooting: fetch failed Error

## Problem
When visiting `http://localhost:3000/catalog/[id]`, you see:

```
Failed to fetch car details for id=7: fetch failed
fetch failed
Server Error at http://localhost:8080/api/cars/7
```

## Root Cause Analysis

The Next.js frontend in `app/catalog/[id]/page.tsx` is trying to call the backend API at:
```
http://localhost:8080/api/cars/7
```

But the request is failing because:

1. **Backend server is NOT running** on port 8080, OR
2. **Backend server crashed** after starting, OR
3. **Network connectivity issue** between frontend and backend, OR
4. **CORS policy blocking the request**

---

## Diagnosis Steps

### Step 1: Check if Backend is Running

```bash
# Check if process is listening on port 8080
lsof -i :8080

# Or try to reach the API directly
curl -X GET http://localhost:8080/api/cars -v
```

**Expected Success Output:**
```json
[
  {
    "id": 1,
    "name": "Toyota Camry",
    "price": 50
  },
  ...
]
```

**If you see: `Connection refused`** → Backend is NOT running

### Step 2: Check Backend Logs

```bash
# If backend crashed, check the logs
tail -100 /home/tandon/Downloads/Car-Rental/backend.log

# Look for errors like:
# - "Port 8080 already in use"
# - "Database connection failed"
# - "Exception starting ApplicationContext"
```

### Step 3: Check Frontend Configuration

The frontend should have CORS configured or the backend should accept it.

File: `/home/tandon/Downloads/Car-Rental/app/catalog/[id]/page.tsx`

Look for lines like:
```typescript
const response = await fetch(`http://localhost:8080/api/cars/${carId}`, { 
    cache: 'no-store' 
})
```

This should match your **actual backend URL and port**.

---

## Solutions

### Solution 1: Start the Backend (Most Common)

```bash
# Terminal 1: Start Backend
cd /home/tandon/Downloads/Car-Rental/backend
mvn clean spring-boot:run

# Wait 15-20 seconds until you see:
# "Started Application in X seconds"
```

Then in Terminal 2:
```bash
# Verify it's working
curl http://localhost:8080/api/cars
```

### Solution 2: Backend Port is Already in Use

```bash
# Find what's using port 8080
lsof -i :8080

# Kill the process (replace PID with actual process ID)
kill -9 <PID>

# Or kill all Java processes
pkill -f java

# Then start backend again
cd /home/tandon/Downloads/Car-Rental/backend
mvn clean spring-boot:run
```

### Solution 3: Backend Crash / Database Issue

Check the backend logs for detailed error:

```bash
cat /home/tandon/Downloads/Car-Rental/backend.log | tail -50

# Or if running with Maven, check console output
# Look for lines starting with ERROR or WARN
```

**Common Backend Errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `Port 8080 already in use` | Another process on 8080 | Kill the process or change port |
| `Failed to create database pool` | Database not running | Start H2 database (usually auto) |
| `Cannot find datasource` | Configuration missing | Check `application.properties` |
| `Connection refused` | Wrong host/port | Verify `localhost:8080` in properties |

### Solution 4: CORS Issue

If backend is running but you get CORS error, add to backend `application.properties`:

```properties
# File: backend/src/main/resources/application.properties
server.servlet.context-path=/api
cors.allow-origins=http://localhost:3000
cors.allow-methods=GET,POST,PUT,DELETE,OPTIONS
```

Or check if there's a CORS configuration class in backend:

```bash
find /home/tandon/Downloads/Car-Rental/backend/src -name "*Cors*" -o -name "*Config*"
```

### Solution 5: Verify Network Connectivity

Sometimes it's a network isolation issue:

```bash
# From frontend machine, test reaching backend
telnet localhost 8080

# Or use nc (netcat)
nc -zv localhost 8080

# Should output: "Connection succeeded" or similar
```

### Solution 6: Frontend Configuration Issue

Check if frontend is pointing to wrong backend URL:

```bash
# Search for hardcoded URLs in frontend
grep -r "localhost:8080" /home/tandon/Downloads/Car-Rental/app/
grep -r "API_URL\|BASE_URL\|BACKEND_URL" /home/tandon/Downloads/Car-Rental/

# Check environment files
cat /home/tandon/Downloads/Car-Rental/.env.local 2>/dev/null
cat /home/tandon/Downloads/Car-Rental/.env.development 2>/dev/null
```

---

## Quick Fix Checklist

- [ ] Backend process is running: `ps aux | grep java`
- [ ] Backend listening on 8080: `lsof -i :8080`
- [ ] Backend responding: `curl http://localhost:8080/api/cars`
- [ ] Frontend can reach backend: `curl http://localhost:3000` (from frontend machine)
- [ ] No CORS errors in browser console (F12 → Console tab)
- [ ] Database is initialized (check backend logs)
- [ ] Firewall allows port 8080 (if on separate machines)

---

## Complete Restart Procedure

If nothing works, do a complete clean restart:

```bash
# Kill all related processes
pkill -f java
pkill -f node
pkill -f npm
pkill -f pytest
pkill -f selenium
sleep 5

# Clear ports
lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
sleep 2

# Start fresh
cd /home/tandon/Downloads/Car-Rental/backend
mvn clean spring-boot:run &
sleep 20

# In new terminal
cd /home/tandon/Downloads/Car-Rental
npm run dev &
sleep 10

# Verify
curl http://localhost:8080/api/cars
curl http://localhost:3000

# In new terminal, run tests
cd /home/tandon/Downloads/Car-Rental-Automation
source testenv/bin/activate
pytest -s tests/test_booking_flow.py -v
```

---

## For Development: Alternative Approaches

### Option A: Mock the API (for testing without backend)

In `app/catalog/[id]/page.tsx`, temporarily replace:

```typescript
// Current (requires real backend):
const response = await fetch(`http://localhost:8080/api/cars/${carId}`)

// Mock data (for testing without backend):
const mockCars = {
  "7": {
    id: 7,
    name: "BMW X5",
    price: 150,
    image: "/cars/bmw-x5.jpg"
  }
}
const response = { ok: true, json: () => Promise.resolve(mockCars[carId]) }
```

### Option B: Run Backend on Different Port

If port 8080 is problematic, use 8081:

```bash
# Start backend on 8081
cd /home/tandon/Downloads/Car-Rental/backend
mvn spring-boot:run -Dspring-boot.run.arguments="--server.port=8081"

# Update frontend to use new port in page.tsx
// Change from: http://localhost:8080/api/cars/${carId}
// To: http://localhost:8081/api/cars/${carId}
```

### Option C: Use Docker

Both services can run in containers:

```bash
# Build backend Docker image
cd /home/tandon/Downloads/Car-Rental/backend
docker build -t car-rental-backend .
docker run -p 8080:8080 car-rental-backend

# In new terminal: Build frontend Docker image
cd /home/tandon/Downloads/Car-Rental
docker build -t car-rental-frontend .
docker run -p 3000:3000 --network host car-rental-frontend
```

---

## Getting More Debug Info

### Enable Debug Logging in Backend

Add to `backend/src/main/resources/application.properties`:

```properties
logging.level.root=INFO
logging.level.org.springframework.web=DEBUG
logging.level.org.springframework.security=DEBUG
```

### Enable Network Debugging in Frontend

In browser F12 (Developer Tools):
1. Go to **Network** tab
2. Try to access `/catalog/7`
3. Find the failed request to `localhost:8080`
4. Click it and check:
   - Status (should be 2xx if working)
   - Response body (for error messages)
   - Headers (for CORS issues)

### Check Frontend Logs

```bash
# If running frontend with npm run dev, watch console output
# Look for errors like:
# - "fetch failed"
# - "CORS error"
# - "net::ERR_CONNECTION_REFUSED"
```

---

## Still Not Working?

If you've tried everything, gather this info and check:

1. **Backend startup logs:**
   ```bash
   mvn clean spring-boot:run 2>&1 | tee backend-startup.log
   # Share the last 100 lines
   tail -100 backend-startup.log
   ```

2. **Frontend build output:**
   ```bash
   npm run build 2>&1 | tee frontend-build.log
   tail -100 frontend-build.log
   ```

3. **Network test from frontend to backend:**
   ```bash
   cd /home/tandon/Downloads/Car-Rental
   node -e "
   fetch('http://localhost:8080/api/cars')
     .then(r => r.json())
     .then(d => console.log('Success:', d))
     .catch(e => console.log('Error:', e.message))
   "
   ```

4. **Full environment info:**
   ```bash
   echo "=== Java ===" && java -version
   echo "=== Maven ===" && mvn -v
   echo "=== Node ===" && node --version
   echo "=== npm ===" && npm -v
   echo "=== Python ===" && python3 --version
   ```

Once you have this info, the issue can be diagnosed quickly!

