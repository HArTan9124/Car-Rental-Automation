# Quick Command Reference

## One-Line Starters

```bash
# Start everything at once (run this from Car-Rental-Automation folder)
bash run_full_stack.sh

# Or start services manually in separate terminals:

# Terminal 1 - Backend
cd /home/tandon/Downloads/Car-Rental/backend && mvn clean spring-boot:run

# Terminal 2 - Frontend
cd /home/tandon/Downloads/Car-Rental && npm run dev

# Terminal 3 - Tests
cd /home/tandon/Downloads/Car-Rental-Automation && source testenv/bin/activate && pytest -s tests/test_booking_flow.py -v
```

## Verify Services

```bash
# Check Backend
curl http://localhost:8080/api/cars -s | head -c 200

# Check Frontend  
curl http://localhost:3000 -s | grep -o "<title>.*</title>"

# Check test environment
cd /home/tandon/Downloads/Car-Rental-Automation && source testenv/bin/activate && python -c "import selenium; print('✅ Selenium:', selenium.__version__)"
```

## Cleanup

```bash
# Kill all processes
pkill -f "java\|node\|npm\|pytest\|selenium"

# Clear ports 3000 and 8080
lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
```

## Run Tests Only (if services already running)

```bash
cd /home/tandon/Downloads/Car-Rental-Automation
source testenv/bin/activate
pytest -s tests/test_booking_flow.py -v
```

## Environment Setup (First Time Only)

```bash
# Backend - no setup needed (Maven handles it)

# Frontend - install dependencies
cd /home/tandon/Downloads/Car-Rental
npm install --legacy-peer-deps

# Tests - create virtualenv and install packages
cd /home/tandon/Downloads/Car-Rental-Automation
python3 -m venv testenv
source testenv/bin/activate
pip install -r requirements.txt
```

## Common Issues & Fixes

| Issue | Command |
|-------|---------|
| Port 8080 in use | `lsof -i :8080 \| awk '{print $2}' \| xargs kill -9` |
| Port 3000 in use | `lsof -i :3000 \| awk '{print $2}' \| xargs kill -9` |
| npm install fails | `npm install --legacy-peer-deps --no-audit` |
| Pytest not found | `source testenv/bin/activate && pip install pytest` |
| Chrome driver fails | `pip install --upgrade webdriver-manager` |
| Selenium stale element | Re-run test: `pytest tests/test_booking_flow.py -v` |

## File Locations

```
/home/tandon/Downloads/Car-Rental/              # Frontend (Next.js)
/home/tandon/Downloads/Car-Rental/backend/      # Backend (Java)
/home/tandon/Downloads/Car-Rental-Automation/   # Tests (Python/Selenium)
/home/tandon/Downloads/Car-Rental-Automation/.env  # Test configuration
```

## Logs & Debug

```bash
# Backend logs
tail -100 /home/tandon/Downloads/Car-Rental/backend.log

# Frontend logs
# Check the terminal where you ran: npm run dev

# Test logs
# Check the terminal where you ran: pytest ...

# Browser console errors
# Open http://localhost:3000 in Chrome, press F12, go to Console tab
```

## More Information

- **Setup Guide:** SETUP_AND_RUN.md
- **Troubleshooting:** TROUBLESHOOTING_FETCH_ERROR.md
- **Test File:** tests/test_booking_flow.py
- **Requirements:** requirements.txt
