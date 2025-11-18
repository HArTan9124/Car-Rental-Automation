# 📖 Documentation Index

## 🚀 Start Here

1. **First Time?** → Read `QUICK_REFERENCE.md` (2 min read)
2. **Need Setup Help?** → Read `SETUP_AND_RUN.md` (10 min read)
3. **Getting an Error?** → Read `TROUBLESHOOTING_FETCH_ERROR.md` (debug guide)

## 📁 File Guide

### Quick Files (for immediate use)
```
├── .env                           ✅ Configuration (already set up)
├── run_full_stack.sh              🚀 One-command startup
├── QUICK_REFERENCE.md             ⚡ Command cheat sheet
└── RESOLUTION_SUMMARY.md          ✅ What was fixed
```

### Comprehensive Guides
```
├── SETUP_AND_RUN.md               📚 Full setup instructions
├── TROUBLESHOOTING_FETCH_ERROR.md 🔍 Debugging guide
└── README_UPDATED.md              📖 Improved documentation
```

## 🎯 By Use Case

### I want to start everything quickly
```bash
bash run_full_stack.sh
```
→ See: QUICK_REFERENCE.md

### I'm setting up for the first time
→ Read: SETUP_AND_RUN.md
```bash
# Terminal 1
cd backend && mvn spring-boot:run

# Terminal 2
npm run dev

# Terminal 3
pytest tests/test_booking_flow.py -v
```

### I'm getting a "fetch failed" error
→ Read: TROUBLESHOOTING_FETCH_ERROR.md
```bash
# Check if backend is running:
curl http://localhost:8080/api/cars
```

### I need to stop and restart services
→ See: QUICK_REFERENCE.md - Cleanup section
```bash
pkill -f "java|node|npm|pytest"
```

### I want to understand the architecture
→ Read: RESOLUTION_SUMMARY.md - Architecture section

### I want to run tests manually
```bash
source testenv/bin/activate
pytest -s tests/test_booking_flow.py -v
```
→ See: QUICK_REFERENCE.md - Test section

## 📊 Documentation Structure

```
DOCUMENTATION
│
├─ QUICK_START (< 5 min)
│  └─ QUICK_REFERENCE.md
│
├─ SETUP (< 30 min)
│  ├─ SETUP_AND_RUN.md
│  └─ run_full_stack.sh
│
├─ DEBUGGING (< 20 min)
│  └─ TROUBLESHOOTING_FETCH_ERROR.md
│
├─ UNDERSTANDING
│  ├─ RESOLUTION_SUMMARY.md
│  └─ README_UPDATED.md
│
└─ CODE
   └─ tests/test_booking_flow.py
```

## 🔑 Key Commands

### Startup
```bash
bash run_full_stack.sh                    # Everything at once
```

### Manual Startup (3 terminals)
```bash
mvn spring-boot:run                       # Backend
npm run dev                               # Frontend
pytest tests/test_booking_flow.py -v      # Tests
```

### Verify Services
```bash
curl http://localhost:8080/api/cars       # Backend
curl http://localhost:3000                # Frontend
```

### Cleanup
```bash
pkill -f "java|node|npm|pytest|selenium"
```

### Run Tests
```bash
pytest -s tests/test_booking_flow.py -v
```

## ✅ What Was Fixed

### Errors Resolved
- ✅ "fetch failed" error → Backend startup guide
- ✅ Port conflicts → Cleanup commands
- ✅ Module not found → Virtual environment setup
- ✅ Pytest hanging → Configuration file (.env)

### Files Created
1. `.env` - Configuration
2. `run_full_stack.sh` - Automated startup
3. `SETUP_AND_RUN.md` - Detailed guide
4. `TROUBLESHOOTING_FETCH_ERROR.md` - Debug guide
5. `QUICK_REFERENCE.md` - Command cheat sheet
6. `RESOLUTION_SUMMARY.md` - What was fixed
7. `README_UPDATED.md` - Improved documentation
8. `INDEX.md` - This file

## 🆘 Common Issues

| Issue | Solution | Docs |
|-------|----------|------|
| fetch failed | Start backend | TROUBLESHOOTING_FETCH_ERROR.md |
| Port in use | Kill process | QUICK_REFERENCE.md |
| npm install fails | Use --legacy-peer-deps | SETUP_AND_RUN.md |
| Chrome error | Update webdriver | TROUBLESHOOTING_FETCH_ERROR.md |
| Don't know what to do | Read this file | INDEX.md |

## 📞 How to Get Help

1. **Quick questions?** → Check `QUICK_REFERENCE.md`
2. **Having errors?** → Check `TROUBLESHOOTING_FETCH_ERROR.md`
3. **Need full setup?** → Read `SETUP_AND_RUN.md`
4. **Want to understand the fix?** → Read `RESOLUTION_SUMMARY.md`

## 🎓 Learning Path

### For Users (Just want to run tests)
1. Read: `QUICK_REFERENCE.md` (2 min)
2. Run: `bash run_full_stack.sh`
3. Done! ✅

### For Developers (Want to understand everything)
1. Read: `RESOLUTION_SUMMARY.md` (5 min)
2. Read: `SETUP_AND_RUN.md` (15 min)
3. Read: `tests/test_booking_flow.py` (understand test)
4. Run tests: `pytest -s tests/test_booking_flow.py -v`
5. Debug: Use `TROUBLESHOOTING_FETCH_ERROR.md` as needed

### For DevOps (Want to deploy)
1. Read: `SETUP_AND_RUN.md` → Docker section
2. Configure: Environment variables
3. Deploy: Using Docker containers
4. Monitor: Check logs in both services

## 📈 Project Structure

```
Car-Rental-Automation/
├── 📚 Documentation
│   ├── INDEX.md (YOU ARE HERE)
│   ├── QUICK_REFERENCE.md
│   ├── SETUP_AND_RUN.md
│   ├── TROUBLESHOOTING_FETCH_ERROR.md
│   ├── RESOLUTION_SUMMARY.md
│   └── README_UPDATED.md
│
├── 🚀 Startup
│   └── run_full_stack.sh
│
├── ⚙️ Configuration
│   └── .env
│
├── 🧪 Tests
│   └── tests/test_booking_flow.py
│
├── 📦 Dependencies
│   ├── requirements.txt
│   └── testenv/ (virtual environment)
│
└── 📥 Downloads
    └── downloads/ (receipt PDFs)
```

## ✨ Next Steps

Choose one:

**Option A: I just want to run it**
```bash
cd /home/tandon/Downloads/Car-Rental-Automation
bash run_full_stack.sh
```

**Option B: I want to understand it first**
→ Read `QUICK_REFERENCE.md` then `SETUP_AND_RUN.md`

**Option C: I'm stuck with an error**
→ Read `TROUBLESHOOTING_FETCH_ERROR.md`

**Option D: I want to know what was fixed**
→ Read `RESOLUTION_SUMMARY.md`

---

**Last Updated:** November 10, 2025
**Status:** ✅ Complete & Ready to Use
**Support:** See the appropriate guide above
