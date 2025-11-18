# Car Rental Automation

This project is a Python-based automation script for booking a car from a car rental website. It uses Selenium to automate the browser interaction and `pytest` for testing the booking flow.

## 🎯 Features

- ✅ Automates the entire car booking process
- ✅ Navigates to catalog and selects cars
- ✅ Fills in booking form with pickup/return dates
- ✅ Confirms booking and downloads receipt PDF
- ✅ Resilient with retry logic and error handling
- ✅ Supports headless mode for CI/CD pipelines

## ⚡ Quick Start

```bash
cd /home/tandon/Downloads/Car-Rental-Automation
bash run_full_stack.sh
```

This single command will:
1. Stop any running processes
2. Start backend API (port 8080)
3. Start frontend app (port 3000)
4. Install Python dependencies
5. Run the automated test

## 📋 Prerequisites

- **Python 3.9+**
- **Google Chrome browser**
- **Java 11+** (for backend)
- **Node.js 18+** (for frontend)

Verify your setup:
```bash
python3 --version
java -version
node --version
npm --version
```

## 🚀 Manual Setup (3 Terminals)

### Terminal 1: Backend API

```bash
cd /home/tandon/Downloads/Car-Rental/backend
mvn clean spring-boot:run
```

Wait for: `Started Application in X seconds (JVM running for Y)`

### Terminal 2: Frontend App

```bash
cd /home/tandon/Downloads/Car-Rental
npm install --legacy-peer-deps  # First time only
npm run dev
```

Wait for: `✓ Ready in XXXms`

### Terminal 3: Run Tests

```bash
cd /home/tandon/Downloads/Car-Rental-Automation
source testenv/bin/activate
pytest -s tests/test_booking_flow.py -v
```

## 🔧 Configuration

Create/update `.env` file in the project root:

```env
BASE_URL=http://localhost:3000
```

This file is already created for you with the correct settings.

## 📊 Test Execution Flow

The automation performs these steps:

1. Navigate to home page
2. Click "Catalog" link
3. Select first available car
4. Fill pickup date (tomorrow)
5. Fill return date (5 days later)
6. Click "Done"
7. Click "Book Now"
8. Verify checkout page loads
9. Click "Confirm & Pay"
10. Verify booking confirmation
11. Download receipt PDF
12. Verify PDF was saved

**Expected Duration:** 30-60 seconds

**Expected Result:** ✅ PASSED [100%]

## 📁 Project Structure

```
Car-Rental-Automation/
├── tests/
│   └── test_booking_flow.py         # Main test file
├── downloads/                        # Downloaded receipts
├── testenv/                          # Python virtualenv
├── .env                              # Configuration
├── requirements.txt                  # Python dependencies
├── run_full_stack.sh                 # One-command startup
├── README.md                         # This file
├── SETUP_AND_RUN.md                  # Detailed setup guide
├── TROUBLESHOOTING_FETCH_ERROR.md    # Debug guide
└── QUICK_REFERENCE.md                # Command cheat sheet
```

## 🆘 Common Issues

### "fetch failed" error at localhost:8080

**Solution:** Backend is not running.

```bash
cd /home/tandon/Downloads/Car-Rental/backend
mvn clean spring-boot:run
```

See `TROUBLESHOOTING_FETCH_ERROR.md` for more details.

### Port 3000 already in use

```bash
lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9
npm run dev
```

### Port 8080 already in use

```bash
lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9
mvn spring-boot:run
```

### Chrome driver fails

```bash
pip install --upgrade webdriver-manager
pytest tests/test_booking_flow.py -v
```

### npm install fails

```bash
npm install --legacy-peer-deps --no-audit
```

## 📚 Documentation

- **SETUP_AND_RUN.md** - Comprehensive setup with all options
- **TROUBLESHOOTING_FETCH_ERROR.md** - Detailed debugging guide
- **QUICK_REFERENCE.md** - Command cheat sheet

## 🔍 Troubleshooting Checklist

- [ ] Backend running: `curl http://localhost:8080/api/cars`
- [ ] Frontend running: `curl http://localhost:3000`
- [ ] Python virtualenv active: `which python` shows testenv path
- [ ] Chrome installed: `which google-chrome` or `which chromium`
- [ ] No process conflicts: `lsof -i :3000 :8080`
- [ ] .env file exists with BASE_URL

## 💻 Running Tests with Options

```bash
# Verbose output
pytest -s tests/test_booking_flow.py -v

# Show local variables on failure
pytest -s tests/test_booking_flow.py -v -l

# Stop on first failure
pytest -s tests/test_booking_flow.py -x

# Show print statements
pytest -s tests/test_booking_flow.py -v --tb=short

# Run with headless browser (modify test file)
# Uncomment: options.add_argument("--headless=new")
pytest tests/test_booking_flow.py
```

## 🧹 Cleanup

Kill all related processes:

```bash
pkill -f "java|node|npm|pytest|selenium"
sleep 2
```

Then restart services as needed.

## 📝 Test Implementation Details

The test includes advanced techniques:

- **Safe Click:** Scrolls element into view and uses JS click for reliability
- **Robust Date Setter:** Uses React's native input handling to set dates
- **Download Wait:** Polls download folder for receipt PDF
- **Retry Logic:** Handles stale elements and transient failures
- **Error Reporting:** Captures browser console errors

See `tests/test_booking_flow.py` for implementation.

## 🎓 Learning Resources

- [Selenium Python Docs](https://selenium-python.readthedocs.io/)
- [pytest Documentation](https://docs.pytest.org/)
- [Next.js Docs](https://nextjs.org/docs)
- [Spring Boot Docs](https://spring.io/projects/spring-boot)

## 📞 Support

If you encounter issues:

1. Check `TROUBLESHOOTING_FETCH_ERROR.md`
2. Review `QUICK_REFERENCE.md` for common commands
3. Check backend logs: `tail /home/tandon/Downloads/Car-Rental/backend.log`
4. Enable debug in browser: F12 → Console tab

## 📄 License

This project is provided as-is for educational and automation purposes.

---

**Last Updated:** November 10, 2025
**Status:** ✅ Ready to use
