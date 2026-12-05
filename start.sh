#!/bin/bash
# PixelPet Startup Script for Raspberry Pi

echo "🎮 PixelPet Starting..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python 3
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 not found. Install with: sudo apt install python3${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python 3 found$(python3 --version)${NC}"

# Check dependencies
echo "Checking dependencies..."

python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}Installing Flask...${NC}"
    pip3 install flask flask-cors requests pillow
fi

python3 -c "from waveshare_epd import epd2in13_V4" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW}Warning: Waveshare display driver not found${NC}"
    echo "Install with: pip3 install waveshare-epd"
    echo "Or: cd ~/e-Paper/RaspberryPi_JetsonNano/python && sudo python3 setup.py install"
fi

echo -e "${GREEN}✓ Dependencies OK${NC}"

# Start services
echo ""
echo -e "${GREEN}Starting PixelPet services...${NC}"
echo "API Server: http://localhost:5000"
echo "Dashboard: http://localhost:5000"
echo ""

# Option 1: Run in foreground
if [ "$1" = "foreground" ]; then
    python3 app.py
fi

# Option 2: Run in background
if [ "$1" = "background" ]; then
    python3 app.py > pixelpet-api.log 2>&1 &
    echo -e "${GREEN}✓ API Server started (PID: $!)${NC}"
    
    # Give API time to start
    sleep 2
    
    python3 display_controller.py > pixelpet-display.log 2>&1 &
    echo -e "${GREEN}✓ Display Controller started (PID: $!)${NC}"
    
    echo ""
    echo "Logs:"
    echo "  API: tail -f pixelpet-api.log"
    echo "  Display: tail -f pixelpet-display.log"
fi

# Option 3: Run each in separate terminal (development)
if [ "$1" = "dev" ]; then
    echo "Starting in development mode..."
    
    # Try to use tmux if available
    if command -v tmux &> /dev/null; then
        tmux new-session -d -s pixelpet
        tmux new-window -t pixelpet -n api -c $(pwd)
        tmux new-window -t pixelpet -n display -c $(pwd)
        
        tmux send-keys -t pixelpet:api "python3 app.py" Enter
        tmux send-keys -t pixelpet:display "sleep 2 && python3 display_controller.py" Enter
        
        echo -e "${GREEN}✓ Started in tmux session 'pixelpet'${NC}"
        echo "Attach with: tmux attach -t pixelpet"
        exit 0
    fi
    
    # Fallback: run in background and show logs
    python3 app.py > pixelpet-api.log 2>&1 &
    API_PID=$!
    echo -e "${GREEN}✓ API Server started (PID: $API_PID)${NC}"
    
    sleep 2
    
    python3 display_controller.py
fi

# Default: show help
if [ -z "$1" ]; then
    echo "Usage: $0 [foreground|background|dev]"
    echo ""
    echo "  foreground - Run API server in foreground (blocking)"
    echo "  background - Run both services in background"
    echo "  dev - Run in development mode (with logging)"
    echo ""
    echo "Examples:"
    echo "  $0 foreground   # Start API, ctrl+c to stop"
    echo "  $0 background   # Start services, they keep running"
    echo "  $0 dev          # Development with live logs"
fi
