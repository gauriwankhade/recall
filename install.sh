#!/bin/bash
# Quick install script for recall

set -e

echo "📦 Installing recall..."

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✓ Using Python $PYTHON_VERSION"

# Install in editable mode
echo "📚 Installing dependencies..."
pip install -e .

echo ""
echo "✅ Installation complete!"
echo ""
echo "Usage:"
echo "  recall \"your query here\""
echo ""
echo "Examples:"
echo "  recall \"docker postgres\""
echo "  recall \"ssh staging\""
echo "  recall \"curl with auth\""
echo ""
echo "First run will index your shell history (~1 min)."
echo ""
