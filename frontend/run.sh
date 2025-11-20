#!/bin/bash
# Run script for AIOps Demo Frontend

echo "Starting AIOps Demo Frontend..."
echo "Backend API: ${BACKEND_API_URL:http://localhost:8000}"
echo ""

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed."
    echo "Please install uv: https://github.com/astral-sh/uv"
    exit 1
fi

# Run Streamlit app with uv
uv run streamlit run app.py

