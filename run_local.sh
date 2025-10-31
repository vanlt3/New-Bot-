#!/bin/bash

# run_local.sh
# Script to set up and run the trading bot on a local machine.

# --- Colors for output ---
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}Starting Trading Bot Setup & Execution...${NC}"

# --- Step 1: Check for Python Environment ---
if ! command -v python &> /dev/null
then
    echo -e "${RED}Python could not be found. Please install Python 3.8 or higher.${NC}"
    exit 1
fi

# --- Step 2: Check for virtual environment and create if not exists ---
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment not found. Creating one...${NC}"
    python -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to create virtual environment.${NC}"
        exit 1
    fi
fi

# --- Step 3: Activate Virtual Environment ---
echo "Activating virtual environment..."
source venv/bin/activate

# --- Step 4: Check and Install Requirements ---
if [ -f "requirements.txt" ]; then
    echo "Checking and installing required packages..."
    pip install -r requirements.txt --quiet
    if [ $? -ne 0 ]; then
        echo -e "${RED}Failed to install requirements from requirements.txt.${NC}"
        deactivate
        exit 1
    fi
else
    echo -e "${RED}requirements.txt not found. Cannot install dependencies.${NC}"
    deactivate
    exit 1
fi

# --- Step 5: Check for .env file ---
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}Warning: .env file not found.${NC}"
    echo "Please create a .env file with your API keys (see .env.example)."
    # Optional: stop execution if .env is mandatory
    # read -p "Do you want to continue without a .env file? (y/n) " -n 1 -r
    # echo
    # if [[ ! $REPLY =~ ^[Yy]$ ]]
    # then
    #     deactivate
    #     exit 1
    # fi
fi

# --- Step 6: Run the Bot ---
echo -e "${GREEN}All checks passed. Running the main application...${NC}"
echo "----------------------------------------------------"

python main.py

echo "----------------------------------------------------"
echo -e "${GREEN}Bot execution finished.${NC}"

# --- Step 7: Deactivate Virtual Environment ---
deactivate
echo "Virtual environment deactivated."
