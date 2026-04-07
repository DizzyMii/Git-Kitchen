#!/bin/bash

# ANSI color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${CYAN}🧑‍🍳 Health Inspector: Checking your Git Kitchen workstations...${NC}"
echo "--------------------------------------------------------"

READY=true

# 1. Check for Git
printf "Checking for Git (The management system)... "
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version)
    echo -e "${GREEN}FOUND! ($GIT_VERSION)${NC}"
else
    echo -e "${RED}MISSING!${NC}"
    echo -e "${YELLOW}  -> Please download and install Git from: https://git-scm.com/downloads${NC}"
    READY=false
fi

# 2. Check for an Editor (VS Code primarily)
printf "Checking for VS Code (Your cutting board)... "
if command -v code &> /dev/null; then
    echo -e "${GREEN}FOUND!${NC}"
else
    echo -e "${YELLOW}MISSING or Not in Path!${NC}"
    echo -e "  -> (Optional) We highly recommend VS Code: https://code.visualstudio.com/"
fi

echo "--------------------------------------------------------"
if [ "$READY" = true ]; then
    echo -e "${GREEN}✅ You passed inspection! Grab an apron, let's get cooking.${NC}"
else
    echo -e "${RED}❌ The Health Inspector found some missing utensils. Please install them before service!${NC}"
fi
