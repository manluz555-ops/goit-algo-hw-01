import random
import string
import time
from queue import Queue


class Request:
    """Модель заявки: унікальний ID, час створення, додаткові дані."""
    def __init__(self, req_id: str, payload: dict | None = None):
        self.id = req_id
        self.created_at = time.strftime("%Y-%m-%d %H:%M:%S")
        self.payload = payload or {}

    def __repr__(self):
        return f"Request(id={self.id}, created_at={self.created_at}, payload={self.payload})"


def generate_unique_id(n: int = 8) -> str:
    """Генерує псевдовипадковий унікальний ID з букв та цифр."""
    alphabet = string.ascii_uppercase + string.digits
    return ''.join(random.choice(alphabet) for _ in range(n))


def generate_request(q: Queue) -> Request:
    """Створює нову заявку та додає її до черги."""
    req = Request(req_id=generate_unique_id(), payload={"priority": random.choice(["low", "medium", "high"])})
    q.put(req)
    print(f"[GENERATE] Додано до черги: {req}")
    return req


def process_request(q: Queue) -> None:
    """Видаляє заявку з черги та 'обробляє' її."""
    if q.empty():
        print("[PROCESS] Черга пуста — нічого обробляти.")
        return
    req = q.get()
    print(f"[PROCESS] Обробка заявки: {req}")
    # Імітація часу обробки (наприклад, залежно від пріоритету)
    delay_map = {"low": 0.2, "medium": 0.4, "high": 0.6}
    delay = delay_map.get(req.payload.get("priority", "medium"), 0.4)
    time.sleep(delay)
    print(f"[DONE] Завершено обробку: {req.id} (пріоритет={req.payload.get('priority')})")


def demo_task_1(run_seconds: int = 5, gen_prob: float = 0.7) -> None:
    """
    Демонстрація роботи сервісного центру:
    - випадково генерує заявки (ймовірність gen_prob щосекунди),
    - обробляє одну заявку кожного циклу.
    """
    q = Queue()
    print("\n=== Демонстрація Завдання 1: Система обробки заявок (Queue) ===")
    start = time.time()
    try:
        while time.time() - start < run_seconds:
            # випадкова генерація нових заявок
            if random.random() < gen_prob:
                generate_request(q)
            # обробляємо одну заявку за цикл
            process_request(q)
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\n[EXIT] Зупинка користувачем.")
    finally:
        # доробити все, що залишилось у черзі
        print("\n[FLUSH] Доробляємо заявки, що залишились у черзі...")
        while not q.empty():
            process_request(q)
        print("[END] Демонстрацію завершено.")