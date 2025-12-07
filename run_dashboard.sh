#!/bin/bash
# Start the Portfolio Monitor Web Dashboard

echo "Starting Portfolio Monitor Dashboard..."
echo ""
echo "Installing dependencies..."
pip install -q flask

echo ""
echo "Starting web server..."
python web/app.py
