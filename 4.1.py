# Константа розміру таблиці (для методу ділення)
M_DIV = 13
# Константа розміру таблиці (для методу множення)
M_MUL = 16
# Константа золотого перетину
A = (5**0.5 - 1) / 2          # ≈ 0.6180339887

# Список вхідних слів (варіант 25)
WORDS = ["Не", "все", "те", "робота", "що", "руки",
         "роблять", "голова", "має", "знати", "що", "робити"]

# Словник позицій українських букв (великі літери)
UA_POSITIONS = {
    'А': 1, 'Б': 2, 'В': 3, 'Г': 4, 'Ґ': 5, 'Д': 6, 'Е': 7, 'Є': 8, 'Ж': 9, 'З': 10,
    'И': 11, 'І': 12, 'Ї': 13, 'Й': 14, 'К': 15, 'Л': 16, 'М': 17, 'Н': 18, 'О': 19,
    'П': 20, 'Р': 21, 'С': 22, 'Т': 23, 'У': 24, 'Ф': 25, 'Х': 26, 'Ц': 27, 'Ч': 28,
    'Ш': 29, 'Щ': 30, 'Ь': 31, 'Ю': 32, 'Я': 33
}

def key_value(word: str) -> int:
    """
    Обчислює числове значення k – суму позицій букв у слові.
    Букви приводяться до верхнього регістру.
    """
    total = 0
    for char in word:
        total += UA_POSITIONS.get(char.upper(), 0)
    return total

# 1. Хеш-функція методом ділення: h(k) = k mod 13
def hash_division(k: int) -> int:
    """h(k) = k mod M_DIV"""
    return k % M_DIV

# 2. Хеш-функція методом множення: h(k) = floor(M_MUL * (k*A mod 1))
def hash_multiplication(k: int) -> int:
    """h(k) = floor(M_MUL * (k*A mod 1))"""
    return int(M_MUL * ((k * A) % 1))

# Побудова відкритої хеш-таблиці (з ланцюжками)
def build_open_hash_table(words: list, hash_func, m: int) -> list:
    """
    Повертає список списків (ланцюжків) довжиною m.
    hash_func – функція, що приймає k і повертає індекс у діапазоні [0, m-1].
    """
    table = [[] for _ in range(m)]
    for word in words:
        k = key_value(word)
        idx = hash_func(k)
        table[idx].append(word)
    return table

# Візуалізація таблиці
def display_hash_table(table: list, m: int, title: str):
    """Друкує таблицю у зручному форматі."""
    print(f"\n--- {title} (M={m}) ---")
    for i, chain in enumerate(table):
        print(f"Індекс {i:02d}: {chain}")

# Виконання для обох хеш-функцій
# 1) Метод ділення
table_div = build_open_hash_table(WORDS, hash_division, M_DIV)
display_hash_table(table_div, M_DIV,
                   "Відкрита хеш-таблиця – метод ділення")

# 2) Метод множення
table_mul = build_open_hash_table(WORDS, hash_multiplication, M_MUL)
display_hash_table(table_mul, M_MUL,
                   "Відкрита хеш-таблиця – метод множення")

