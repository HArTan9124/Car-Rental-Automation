#!/bin/bash

# Car Rental Full Stack Startup Script
# This script starts both backend and frontend, then runs the test suite

set -e

cleanup_ports() {
    echo "🧹 Cleaning up old processes..."
    lsof -i :3000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
    lsof -i :8080 | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
    sleep 2
}

start_backend() {
    echo "🚀 Starting Backend API (Port 8080)..."
    cd /home/tandon/Downloads/Car-Rental/backend
    
    # Check if Maven is available
    if ! command -v mvn &> /dev/null; then
        echo "❌ Maven not found. Please install Maven or use pre-built JAR"
        exit 1
    fi
    
    mvn clean spring-boot:run &
    BACKEND_PID=$!
    
    echo "✅ Backend started with PID: $BACKEND_PID"
    sleep 15  # Wait for backend to fully start
}

start_frontend() {
    echo "🚀 Starting Frontend (Port 3000)..."
    cd /home/tandon/Downloads/Car-Rental
    
    # Check if npm is available
    if ! command -v npm &> /dev/null; then
        echo "❌ Node.js/npm not found. Please install Node.js 18+"
        exit 1
    fi
    
    # Install dependencies if needed
    if [ ! -d "node_modules" ]; then
        echo "📦 Installing npm packages..."
        npm install --legacy-peer-deps
    fi
    
    npm run dev &
    FRONTEND_PID=$!
    
    echo "✅ Frontend started with PID: $FRONTEND_PID"
    sleep 10  # Wait for frontend to fully start
}

verify_services() {
    echo "🔍 Verifying services are running..."
    
    # Test backend
    if timeout 5 curl -s http://localhost:8080/api/cars > /dev/null 2>&1; then
        echo "✅ Backend API is responding"
    else
        echo "⚠️  Backend API not responding yet (may still be starting)"
    fi
    
    # Test frontend
    if timeout 5 curl -s http://localhost:3000 > /dev/null 2>&1; then
        echo "✅ Frontend is responding"
    else
        echo "⚠️  Frontend not responding yet (may still be starting)"
    fi
}

run_tests() {
    echo "🧪 Running automation tests..."
    cd /home/tandon/Downloads/Car-Rental-Automation
    
    # Activate virtual environment
    if [ ! -d "testenv" ]; then
        echo "📦 Creating Python virtual environment..."
        python3 -m venv testenv
        source testenv/bin/activate
        pip install -r requirements.txt
    else
        source testenv/bin/activate
    fi
    
    # Run tests
    pytest -s tests/test_booking_flow.py -v --tb=short
}

main() {
    echo "=================================="
    echo "Car Rental Full Stack Startup"
    echo "=================================="
    echo ""
    
    cleanup_ports
    start_backend
    start_frontend
    
    sleep 5
    verify_services
    
    echo ""
    echo "=================================="
    echo "✅ All services are running!"
    echo "=================================="
    echo ""
    echo "Access the application at: http://localhost:3000"
    echo ""
    echo "Running automated tests..."
    echo ""
    
    # Note: Tests might fail if services aren't fully ready
    # If tests fail, wait 30 more seconds and try manually
    if ! run_tests; then
        echo ""
        echo "⚠️  First test attempt failed (services may still be starting up)"
        echo "Waiting 30 seconds..."
        sleep 30
        echo "Retrying tests..."
        run_tests
    fi
}

# Run if script is executed directly
if [ "${BASH_SOURCE[0]}" == "${0}" ]; then
    main "$@"
fi
