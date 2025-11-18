# Константа розміру таблиці (метод ділення)
M_DIV = 13
# Константа розміру таблиці (метод множення)
M_MUL = 16
# Константа золотого перетину
A = (5**0.5 - 1) / 2          # ≈ 0.6180339887

# Список вхідних слів (варіант 25)
WORDS = ["Не", "все", "те", "робота", "що", "руки",
         "роблять", "голова", "має", "знати", "що", "робити"]

# Словник позицій українських букв
UA_POSITIONS = {
    'А': 1, 'Б': 2, 'В': 3, 'Г': 4, 'Ґ': 5, 'Д': 6, 'Е': 7, 'Є': 8, 'Ж': 9, 'З': 10,
    'И': 11, 'І': 12, 'Ї': 13, 'Й': 14, 'К': 15, 'Л': 16, 'М': 17, 'Н': 18, 'О': 19,
    'П': 20, 'Р': 21, 'С': 22, 'Т': 23, 'У': 24, 'Ф': 25, 'Х': 26, 'Ц': 27, 'Ч': 28,
    'Ш': 29, 'Щ': 30, 'Ь': 31, 'Ю': 32, 'Я': 33
}

def key_value(word: str) -> int:
    """
    Обчислює k – суму позицій букв у слові.
    """
    total = 0
    for char in word:
        total += UA_POSITIONS.get(char.upper(), 0)
    return total

# 1. Первинна хеш-функція методом ділення
def primary_hash_division(key: str) -> int:
    """h(k) = (сума позицій букв) mod M_DIV."""
    return key_value(key) % M_DIV

# 2. Первинна хеш-функція методом множення
def primary_hash_multiplication(key: str) -> int:
    """h(k) = floor(M_MUL * (k*A mod 1))."""
    k = key_value(key)
    return int(M_MUL * ((k * A) % 1))

# Побудова закритої хеш-таблиці (лінійне зондування)
def build_closed_hash_table(words: list, primary_hash_func, m: int) -> list:
    """
    Будує хеш-таблицю з відкритою адресацією.
    Використовує лінійне дослідження: h(k,i) = (h(k) + i) mod m.
    """
    hash_table = [None] * m
    inserted_count = 0

    for word in words:
        start_address = primary_hash_func(word)
        address = start_address

        for i in range(m):
            address = (start_address + i) % m
            if hash_table[address] is None:
                hash_table[address] = word
                inserted_count += 1
                break
        else:
            print(f"Помилка: Таблиця заповнена. Не вдалося додати слово: {word}")
            return hash_table

    return hash_table

# Візуалізація таблиці
def display_hash_table(table: list, m: int, title: str):
    """Виводить хеш-таблицю у зручному форматі."""
    print(f"\n--- {title} (M={m}) ---")
    print("Індекс | Слово")
    print("-------|-------")
    for i, item in enumerate(table):
        value = item if item is not None else "(NULL)"
        print(f"{i:02d} | {value}")

# Виконання
# 1. Метод ділення
hash_table_div = build_closed_hash_table(WORDS, primary_hash_division, M_DIV)
display_hash_table(hash_table_div, M_DIV,
                   "Хеш-таблиця (Відкрита адресація, метод ділення)")

# 2. Метод множення
hash_table_mul = build_closed_hash_table(WORDS, primary_hash_multiplication, M_MUL)
display_hash_table(hash_table_mul, M_MUL,
                   "Хеш-таблиця (Відкрита адресація, метод множення)")