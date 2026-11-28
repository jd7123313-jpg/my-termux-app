#!/usr/bin/env python3
"""내 스마트폰용 Termux 가상환경 진단/유틸리티 툴킷 (Fastboot/ADB 스타일 메뉴)"""

import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime


def run_cmd(cmd: str) -> str:
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        out = res.stdout.strip() or res.stderr.strip()
        return out if out else "(출력 없음)"
    except Exception as exc:
        return f"(오류: {exc})"


def show_device_info() -> None:
    print("\n--- [기기 & 가상환경 정보] ---")
    print(f"현재 시간      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Python 실행기  : {sys.executable}")
    print(f"가상환경(venv) : {os.environ.get('VIRTUAL_ENV', '비활성화')}")
    print(f"아키텍처       : {platform.machine()}")
    print(f"안드로이드 모델: {run_cmd('getprop ro.product.model')}")
    print(f"안드로이드 버전: {run_cmd('getprop ro.build.version.release')}")

    usage = shutil.disk_usage(os.path.expanduser("~"))
    free_gb = usage.free / (1024 ** 3)
    total_gb = usage.total / (1024 ** 3)
    print(f"저장공간(여유) : {free_gb:.2f} GB / {total_gb:.2f} GB")


def show_linux_vm_guide() -> None:
    print("\n--- [Termux 리눅스 가상환경 (proot-distro)] ---")
    print("루팅 없이 Ubuntu/Debian 리눅스 가상환경을 설치하려면 아래 명령을 실행하세요:")
    print("  pkg install -y proot-distro")
    print("  proot-distro install ubuntu")
    print("  proot-distro login ubuntu")


def main() -> None:
    while True:
        print("\n==========================================")
        print("  My Phone Toolkit (Termux venv 실행 중)")
        print("==========================================")
        print("1. 기기 및 가상환경 상태 확인 (getvar 스타일)")
        print("2. 네트워크 / IP 상태 확인")
        print("3. 실행 중인 프로세스 확인")
        print("4. Ubuntu 리눅스 가상환경(proot-distro) 안내")
        print("0. 종료")

        try:
            choice = input("\n선택 > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n종료합니다.")
            break
        if choice == "1":
            show_device_info()
        elif choice == "2":
            print("\n--- [네트워크 정보] ---")
            print(run_cmd("ip addr show wlan0 2>/dev/null || ifconfig 2>/dev/null"))
        elif choice == "3":
            print("\n--- [프로세스 목록] ---")
            print(run_cmd("ps -A | head -n 20"))
        elif choice == "4":
            show_linux_vm_guide()
        elif choice == "0":
            print("종료합니다.")
            break
        else:
            print("올바른 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()
