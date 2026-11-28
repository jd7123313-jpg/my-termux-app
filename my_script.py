#!/usr/bin/env python3
import math

def calc():
    print("\n===== 계산기 =====")
    print("수식을 입력하세요 (종료: q)")
    print("예: 2+3, 10/3, 2**8, sqrt(16), sin(45)")
    print("==================\n")

    safe = {
        "sqrt": math.sqrt, "abs": abs, "round": round,
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "log": math.log10, "ln": math.log,
        "pi": math.pi, "e": math.e,
        "pow": pow, "factorial": math.factorial,
    }

    while True:
        try:
            expr = input(">> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not expr or expr.lower() == "q":
            break
        try:
            result = eval(expr, {"__builtins__": {}}, safe)
            print(f"= {result}")
        except ZeroDivisionError:
            print("오류: 0으로 나눌 수 없습니다")
        except Exception as e:
            print(f"오류: {e}")

if __name__ == "__main__":
    calc()
