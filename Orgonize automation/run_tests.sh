#!/bin/bash

# Orgonize QA Framework Test Runner Script

set -e

echo "================================================"
echo "Orgonize QA Automation Framework Test Runner"
echo "================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
show_help() {
    echo ""
    echo "Usage: ./run_tests.sh [COMMAND] [OPTIONS]"
    echo ""
    echo "Commands:"
    echo "  smoke              Run smoke tests"
    echo "  regression         Run regression tests"
    echo "  all                Run all tests"
    echo "  report             Generate Allure report"
    echo "  setup              Setup environment"
    echo "  help               Show this help message"
    echo ""
    echo "Options:"
    echo "  --headed           Run tests in headed mode (show browser)"
    echo "  --debug            Enable debug mode"
    echo "  --slow=MS          Add slowdown in milliseconds"
    echo "  --browsers=LIST    Comma-separated browser list"
    echo ""
    echo "Examples:"
    echo "  ./run_tests.sh smoke"
    echo "  ./run_tests.sh smoke --headed"
    echo "  ./run_tests.sh all --headed --slow=500"
    echo ""
}

setup_environment() {
    echo -e "${YELLOW}Setting up environment...${NC}"
    
    if [ ! -d "venv" ]; then
        echo "Creating virtual environment..."
        python -m venv venv
    fi
    
    echo "Activating virtual environment..."
    source venv/Scripts/activate || source venv/bin/activate
    
    echo "Installing dependencies..."
    pip install -r requirements.txt > /dev/null
    
    echo "Installing Playwright browsers..."
    playwright install chromium > /dev/null
    
    echo -e "${GREEN}Environment setup complete!${NC}"
}

run_smoke_tests() {
    echo -e "${YELLOW}Running smoke tests...${NC}"
    pytest -m smoke -v $PYTEST_OPTS
}

run_regression_tests() {
    echo -e "${YELLOW}Running regression tests...${NC}"
    pytest -m regression -v $PYTEST_OPTS
}

run_all_tests() {
    echo -e "${YELLOW}Running all tests...${NC}"
    pytest -v $PYTEST_OPTS
}

generate_report() {
    echo -e "${YELLOW}Generating Allure report...${NC}"
    
    if command -v allure &> /dev/null; then
        allure serve allure-results
    else
        echo -e "${RED}Allure not installed. Install with: pip install allure-pytest${NC}"
        exit 1
    fi
}

# Parse arguments
COMMAND=${1:-help}
PYTEST_OPTS=""
HEADLESS=true

for arg in "$@"; do
    case $arg in
        --headed)
            HEADLESS=false
            shift
            ;;
        --debug)
            PYTEST_OPTS="$PYTEST_OPTS -v --tb=long -s"
            shift
            ;;
        --slow=*)
            SLOWMO="${arg#*=}"
            shift
            ;;
        --browsers=*)
            BROWSERS="${arg#*=}"
            shift
            ;;
        *)
            ;;
    esac
done

# Export environment variables
export HEADLESS=$HEADLESS
if [ ! -z "$SLOWMO" ]; then
    export SLOWMO=$SLOWMO
fi

# Main execution
case $COMMAND in
    setup)
        setup_environment
        ;;
    smoke)
        run_smoke_tests
        ;;
    regression)
        run_regression_tests
        ;;
    all)
        run_all_tests
        ;;
    report)
        generate_report
        ;;
    help)
        show_help
        ;;
    *)
        echo -e "${RED}Unknown command: $COMMAND${NC}"
        show_help
        exit 1
        ;;
esac

# Exit message
if [ $? -eq 0 ]; then
    echo -e "${GREEN}Tests completed successfully!${NC}"
else
    echo -e "${RED}Tests failed!${NC}"
    exit 1
fi
