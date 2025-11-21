import time
import random
import string
from queue import Queue
from collections import deque
def is_palindrome(text: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом:
    - ігнорує регістр, пробіли та небуквено-цифрові символи
    - працює з парною/непарною довжиною
    """
    normalized = ''.join(ch.lower() for ch in text if ch.isalnum())
    d = deque(normalized)
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


def demo_task_2() -> None:
    print("\n=== Демонстрація Завдання 2: Паліндром (deque) ===")
    samples = [
        "Level",
        "Новон",
        "А роза упала на лапу Азора",
        "Паліндром?",
        "123321",
        "123421"
    ]
    for s in samples:
        print(f"'{s}': {'паліндром' if is_palindrome(s) else 'не паліндром'}")