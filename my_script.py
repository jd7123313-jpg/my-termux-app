#!/usr/bin/env python3
"""GitHub에서 다운로드되어 Termux에서 실행되는 기본 Python 파일"""

from datetime import datetime


def main() -> None:
    print("==========================================")
    print(" Python 파일 다운로드 및 실행 성공!")
    print("==========================================")
    print(f"실행 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("my_script.py 내용을 원하는 코드로 수정해서 사용하세요.")


if __name__ == "__main__":
    main()
