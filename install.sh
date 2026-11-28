#!/data/data/com.termux/files/usr/bin/bash
set -e

# ==============================================================================
# 다운로드할 본인의 Python 파일 주소 (GitHub Raw URL)
# 본인의 다른 .py 파일 주소로 바꾸려면 아래 URL만 수정하세요.
# ==============================================================================
PYTHON_FILE_URL="https://raw.githubusercontent.com/jd7123313-jpg/my-termux-app/main/my_script.py"
TARGET_FILE="my_script.py"

echo "[1/3] 패키지 목록 업데이트 및 업그레이드 중..."
DEBIAN_FRONTEND=noninteractive pkg update -y && DEBIAN_FRONTEND=noninteractive pkg upgrade -y

echo "[2/3] Python 설치 여부 확인 중..."
if ! command -v python >/dev/null 2>&1; then
    echo "Python이 없어 설치를 진행합니다..."
    pkg install python -y
else
    echo "Python이 이미 설치되어 있습니다. ($(python --version))"
fi

# curl이 없으면 설치
if ! command -v curl >/dev/null 2>&1; then
    pkg install curl -y
fi

echo "[3/3] GitHub에서 Python 파일 다운로드 중: $PYTHON_FILE_URL"
curl -fsSL "$PYTHON_FILE_URL" -o "$TARGET_FILE"

echo "다운로드 완료! ($TARGET_FILE)"
echo "실행합니다..."
python "$TARGET_FILE"
