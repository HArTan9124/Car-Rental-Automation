# Car Rental Automation - Complete Setup & Run Guide

## Overview
This project automates the car rental booking flow using Selenium. It requires:
1. **Backend API** running on `localhost:8080` (Java/Spring Boot)
2. **Frontend App** running on `localhost:3000` (Next.js)
3. **Test Suite** running in Python with pytest

---

## Prerequisites

### System Requirements
- **Python 3.9+** (for automation tests)
- **Java 11+** (for backend)
- **Node.js 18+** (for frontend)
- **Google Chrome** (for Selenium)

### Verify Installations
```bash
python3 --version      # Should be 3.9+
java -version          # Should be 11+
node --version         # Should be 18+
npm --version
```

---

## Step 1: Kill Any Existing Processes

Before starting, clean up any lingering processes on the required ports:

```bash
# Kill anything on port 3000
lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true

# Kill anything on port 8080
lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true

# Wait a moment
sleep 2
```

---

## Step 2: Start the Backend API (Port 8080)

The backend is a Java Spring Boot application.

```bash
cd /home/tandon/Downloads/Car-Rental/backend

# Option A: Using Maven (if you have Maven installed)
mvn spring-boot:run

# Option B: Using Java directly (if JAR is pre-built)
java -jar target/car-rental-0.0.1-SNAPSHOT.jar

# Option C: From the main directory
cd /home/tandon/Downloads/Car-Rental
mvn -f backend/pom.xml spring-boot:run
```

**Expected Output:**
```
Started Application in X seconds (JVM running for Y)
Listening on port 8080
```

**Troubleshooting:**
- If port 8080 is in use: `lsof -i :8080` and kill the process
- If Java is not found: Install JDK 11+ and set `JAVA_HOME`
- If Maven is not found: Install Maven or use a pre-built JAR

---

## Step 3: Start the Frontend App (Port 3000)

The frontend is a Next.js React application. Run this in a **separate terminal**.

```bash
cd /home/tandon/Downloads/Car-Rental

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Expected Output:**
```
> ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

**Troubleshooting:**
- If npm modules are missing: `npm install --legacy-peer-deps`
- If port 3000 is in use: Change it with `PORT=4000 npm run dev`
- If build fails: `rm -rf .next node_modules && npm install && npm run build`

---

## Step 4: Verify Both Services Are Running

Open two separate terminals to check:

```bash
# Terminal 1: Check Backend API
curl -X GET http://localhost:8080/api/cars 2>/dev/null | head -c 100

# Terminal 2: Check Frontend
curl -X GET http://localhost:3000 2>/dev/null | grep -o "<title>.*</title>" || echo "Frontend is running"
```

**Expected:**
- Backend returns car data JSON
- Frontend returns HTML with page title

---

## Step 5: Run the Automation Tests

Once both services are running, run the tests in a **third terminal**:

```bash
cd /home/tandon/Downloads/Car-Rental-Automation

# Activate the virtual environment
source testenv/bin/activate

# Run the test with verbose output
pytest -s tests/test_booking_flow.py -v

# Or with live browser view (remove headless mode if commented)
pytest -s tests/test_booking_flow.py -v --tb=short
```

**Expected Output:**
```
🌐 Navigating to: http://localhost:3000
✅ Page loaded successfully
✅ Navigated to catalog
✅ Opened first car details
✅ Booking form visible
📅 Setting 'Pickup Date' → YYYY-MM-DD
✅ 'Pickup Date' now = YYYY-MM-DD
...
🎯 Receipt download verified successfully!
tests/test_booking_flow.py::test_booking_flow PASSED [100%]
```

---

## Complete Startup Script (All-in-One)

Create a file `run_all.sh`:

```bash
#!/bin/bash
set -e

echo "🧹 Cleaning up old processes..."
lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
sleep 2

echo "🚀 Starting backend (Port 8080)..."
cd /home/tandon/Downloads/Car-Rental
mvn -f backend/pom.xml spring-boot:run &
BACKEND_PID=$!

sleep 10  # Wait for backend to start

echo "🚀 Starting frontend (Port 3000)..."
cd /home/tandon/Downloads/Car-Rental
npm run dev &
FRONTEND_PID=$!

sleep 10  # Wait for frontend to start

echo "✅ Both services started!"
echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "To run tests:"
echo "  cd /home/tandon/Downloads/Car-Rental-Automation"
echo "  source testenv/bin/activate"
echo "  pytest -s tests/test_booking_flow.py -v"
echo ""
echo "To stop services:"
echo "  kill $BACKEND_PID $FRONTEND_PID"

wait
```

Make it executable and run:
```bash
chmod +x run_all.sh
./run_all.sh
```

---

## Troubleshooting Common Issues

### 1. "Port 8080 already in use"
```bash
lsof -i :8080
kill -9 <PID>
```

### 2. "Port 3000 already in use"
```bash
lsof -i :3000
kill -9 <PID>
```

### 3. "fetch failed" error in Next.js
- Ensure backend is running on port 8080
- Check backend logs: `tail -f /home/tandon/Downloads/Car-Rental/backend.log`
- Test API directly: `curl http://localhost:8080/api/cars`

### 4. Tests timeout or Chrome won't start
- Ensure Chrome is installed: `which google-chrome` or `which chromium`
- Check Selenium driver: `python -c "from selenium import webdriver; print(webdriver.__version__)"`
- Try headless mode: Uncomment `options.add_argument("--headless=new")` in test

### 5. Module not found errors in tests
```bash
source testenv/bin/activate
pip install -r requirements.txt
```

---

## Environment Configuration

The `.env` file should contain:
```
BASE_URL=http://localhost:3000
```

Location: `/home/tandon/Downloads/Car-Rental-Automation/.env`

---

## Expected Test Flow

1. Navigate to `http://localhost:3000`
2. Click "Catalog" link
3. Click first car in the list
4. Fill in Pickup Date (tomorrow) and Return Date (5 days later)
5. Click "Done" to confirm dates
6. Click "Book Now"
7. Proceed to checkout page
8. Click "Confirm & Pay"
9. Verify booking confirmation
10. Download receipt PDF
11. Assert PDF file was created

---

## Performance Tips

- **Backend startup time:** 10-20 seconds
- **Frontend startup time:** 5-10 seconds
- **Test execution time:** 30-60 seconds (depending on browser speed)

---

## Next Steps

After everything is running:
1. Run tests manually to verify the flow works
2. Capture screenshots for documentation
3. Add CI/CD pipeline integration
4. Scale tests for parallel execution

