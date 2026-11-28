#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "=========================================="
echo " Termux 가상환경(venv) 및 툴킷 자동 설치"
echo "=========================================="

# 1. Python 설치 확인
if ! command -v python >/dev/null 2>&1; then
    echo "[1/3] Python 설치 중..."
    pkg update -y && pkg install -y python
else
    echo "[1/3] Python이 이미 설치되어 있습니다."
fi

# 2. Python 가상환경(.venv) 생성
if [ ! -d ".venv" ]; then
    echo "[2/3] Python 가상환경(.venv) 생성 중..."
    python -m venv .venv
else
    echo "[2/3] 기존 가상환경(.venv)을 사용합니다."
fi

# 3. 가상환경 활성화 및 툴킷 실행
echo "[3/3] 가상환경 활성화 및 My Phone Toolkit 실행..."
# shellcheck disable=SC1091
source .venv/bin/activate
python toolkit.py
