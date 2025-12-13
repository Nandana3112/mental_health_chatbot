#!/bin/bash
# Setup script for Mental Health Chatbot

echo "Setting up Mental Health Chatbot..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
if ! pip install -r app/req.txt; then
    echo "Error: Failed to install dependencies."
    exit 1
fi

echo ""
echo "Setup complete!"
echo ""
echo "To run the application:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Start the backend: uvicorn app.main:app --reload"
echo "3. In another terminal, activate venv and start the frontend: streamlit run frontend/app.py"
echo ""
echo "Note: Make sure LM Studio is running on http://localhost:1234 for LLM functionality."
