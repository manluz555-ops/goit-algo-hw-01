import time
import random
import string
from queue import Queue
from collections import deque
BRACKETS_PAIRS = {
    ')': '(',
    ']': '[',
    '}': '{',
}


def check_brackets_balance(expression: str) -> bool:
    """
    Перевіряє симетрію дужок (), [], {} у рядку.
    Повертає True, якщо збалансовано, False — якщо ні.
    """
    stack: list[str] = []
    for ch in expression:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != BRACKETS_PAIRS[ch]:
                return False
            stack.pop()
        else:
            # інші символи ігноруємо
            continue
    return len(stack) == 0


def demo_task_3() -> None:
    print("\n=== Демонстрація Завдання 3: Симетрія дужок (stack) ===")
    samples = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",   # Симетрично
        "( 23 ( 2 - 3);",              # Несиметрично
        "( 11 }",                      # Несиметрично
        "({[]})",                      # Симетрично
        "([)]",                        # Несиметрично
    ]
    for s in samples:
        print(f"{s}: {'Симетрично' if check_brackets_balance(s) else 'Несиметрично'}")