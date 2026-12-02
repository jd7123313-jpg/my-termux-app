#!/data/data/com.termux/files/usr/bin/bash
set -e

PYTHON_FILE_URL="https://raw.githubusercontent.com/jd7123313-jpg/my-termux-app/main/my_script.py"

DEBIAN_FRONTEND=noninteractive pkg update -y && DEBIAN_FRONTEND=noninteractive pkg upgrade -y
command -v curl >/dev/null 2>&1 || pkg install -y curl

if ! command -v python >/dev/null 2>&1 || ! command -v pip >/dev/null 2>&1; then
    pkg install -y python python-pip
fi

pip install requests

curl -fsSL "$PYTHON_FILE_URL" -o my_script.py
python my_script.py
