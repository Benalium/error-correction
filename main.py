# type: ignore

# 1. Логическая ошбика

def is_leap_year_fixed(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

def find_max_number(numbers):
    """Находит максимальное число в списке"""
    if not numbers:
        return None

    max_num = -2147483648
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

def count_even_numbers(numbers):
    """Считает количество чётных чисел"""
    count = 0
    for i in range(len(numbers)):  # Ошибка 3: проверка индекса вместо значения
        if numbers[i] % 2 == 0:
            count += 1
    return count

# 2. Ошибка вычислений

def calculate_discounted_price(price, discount_percent):
    """Вычисляет цену после скидки"""
    # ИСПРАВЛЕНО: используем float для точности
    discount_amount = price * discount_percent / 100.0
    final_price = price - discount_amount
    return round(final_price, 2)  # Округляем до копеек для денег


def calculate_bmi(weight_kg, height_cm):
    """Вычисляет индекс массы тела (ИМТ) с округлением до 1 знака"""
    # ИСПРАВЛЕНО: Проверка входных данных и корректное вычисление
    if height_cm <= 0 or weight_kg <= 0:
        return None  # Некорректные данные

    height_m = height_cm / 100.0  # Правильно переводим см в метры
    bmi = weight_kg / (height_m * height_m)
    return round(bmi, 1)  # ИМТ обычно округляют до 1 знака


def split_total_amount(total, num_people):
    """Распределяет общую сумму между людьми поровну без потери точности"""
    # ИСПРАВЛЕНО: Точное распределение без округления до целого
    if num_people <= 0:
        return []

    amount_per_person = total / num_people
    return round(amount_per_person, 2)  # Округляем до копеек, а не до целого

# 3. Ошибка синтаксиса

def calculate_stats(numbers):  # Исправлено: добавлено двоеточие
    total = 0
    count = 0

    for num in numbers:  # Исправлено: добавлено двоеточие
        total += num
        count += 1

    average = total / count
    return average

result = calculate_stats([1, 2, 3, 4, 5])  # Исправлено: добавлена закрывающая скобка
print(f"Среднее: {result}")

# 4. Ошибка документации

def find_maximum(numbers):
    """
    Находит максимальное значение в списке чисел.  # Исправлено: минимальное → максимальное

    Args:
        numbers (list): Список чисел для обработки.

    Returns:
        float: Максимальное значение из списка.  # Исправлено: минимальное → максимальное

    Examples:
        >>> find_maximum([1, 2, 3])
        3  # Исправлено: 1 → 3
    """
    if not numbers:
        return None

    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_va


def calculate_average(values):
    """
    Вычисляет среднее арифметическое элементов в списке.  # Исправлено: сумму → среднее арифметическое

    Args:
        values (list): Список числовых значений.

    Returns:
        float: Среднее арифметическое всех элементов.  # Исправлено: сумма → среднее арифметическое
    """
    if not values:
        return 0

    total = sum(values)
    average = total / len(values)
    return average


def is_even(number):
    """
    Проверяет, является ли число чётным.  # Исправлено: нечётным → чётным

    Args:
        number (int): Число для проверки.

    Returns:
        bool: True если число чётное, False если нечётное.  # Исправлено: нечётное/чётное местами
    """
    return number % 2 == 0

# 5. Ошибка перегрузки

def stack_overflow_example():
    # Ошибка перегрузки 1: Переполнение стека вызовов (бесконечная рекурсия)
    def recursive_function(n):
        # Условие выхода никогда не выполнится из-за ошибки
        if n <= 0:
            return 0
        return recursive_function(n + 1) + 1  # Всегда увеличиваем n

    try:
        result = recursive_function(1)
        print(f"Результат рекурсии: {result}")
    except RecursionError as e:
        print(f"Ошибка переполнения стека: {e}")


def list_overflow_example():
    # Ошибка перегрузки 2: Создание огромного списка в памяти
    try:
        # Пытаемся создать список, который не поместится в памяти
        huge_list = [0] * (10**9)  # 1 миллиард элементов (~8 ГБ памяти для int)
        print(f"Размер списка: {len(huge_list)}")
    except MemoryError as e:
        print(f"Ошибка переполнения памяти: {e}")


def string_concatenation_overflow():
    # Ошибка перегрузки 3: Построение огромной строки
    try:
        result = ""
        # Конкатенация строк в цикле создаёт много промежуточных объектов
        for i in range(10**7):  # 10 миллионов итераций
            result += str(i)  # Каждый раз создаётся новая строка
            if len(result) > 10**6:  # Остановимся на 1 МБ для демонстрации
                break
        print(f"Длина строки: {len(result)} символов")
    except MemoryError as e:
        print(f"Ошибка переполнения памяти при конкатенации: {e}")

# 6. Ошибка синхронизации

import threading
import time

# Общий ресурс
balance = 100
lock = threading.Lock()

# Ошибка синхронизации 1: Race condition (состояние гонки)
def withdraw_without_sync(amount):
    global balance
    # Нет синхронизации доступа к общему ресурсу
    current_balance = balance
    time.sleep(0.001)  # Имитация задержки
    balance = current_balance - amount
    print(f"Снято {amount}, баланс: {balance}")


# Ошибка синхронизации 2: Deadlock (взаимная блокировка)
def transfer_money_deadlock(account_from, account_to, amount):
    # Пытаемся захватить блокировки в разном порядке
    with account_from.lock:
        time.sleep(0.01)
        with account_to.lock:  # Может никогда не дождаться
            account_from.balance -= amount
            account_to.balance += amount


# Ошибка синхронизации 3: Livelock (активная блокировка)
def livelock_example():
    person_a_has_knife = True
    person_b_has_fork = True

    def person_a():
        nonlocal person_a_has_knife, person_b_has_fork
        while person_a_has_knife and person_b_has_fork:
            # Отдаём нож, но тут же берём обратно
            person_a_has_knife = False
            time.sleep(0.01)
            if not person_b_has_fork:
                person_a_has_knife = True  # Снова берём нож

    def person_b():
        nonlocal person_a_has_knife, person_b_has_fork
        while person_a_has_knife and person_b_has_fork:
            # Отдаём вилку, но тут же берём обратно
            person_b_has_fork = False
            time.sleep(0.01)
            if not person_a_has_knife:
                person_b_has_fork = True  # Снова берём вилку

# 7. Аппаратная ошибка

import os
import sys
import ctypes
import random

# Ошибка 1: Проблемы с памятью (аппаратная ошибка RAM)
def simulate_memory_corruption():
    """
    Симуляция аппаратной ошибки в оперативной памяти
    (в реальности это может быть битая ячейка памяти)
    """
    print("=== Симуляция ошибки памяти ===")

    try:
        # В реальной аппаратной ошибке здесь может произойти:
        # - Чтение неверных данных из памяти
        # - Запись в повреждённую область памяти

        # Пример: переменная внезапно меняет значение без записи
        important_data = 42
        print(f"Исходное значение: {important_data}")

        # Симуляция: "случайное" изменение бита в памяти
        # (В реальной аппаратной ошибке это происходит на уровне железа)
        if random.random() < 0.001:  # 0.1% шанс "аппаратного сбоя"
            # Изменяем один бит (симуляция bit flip из-за космических лучей)
            corrupted = important_data ^ (1 << random.randint(0, 31))
            print(f"⚡ АППАРАТНАЯ ОШИБКА: значение изменилось с {important_data} на {corrupted}")
            important_data = corrupted

        # Использование "повреждённого" значения
        result = 100 / important_data
        print(f"Результат вычисления: {result}")

    except ZeroDivisionError:
        print("❌ КРИТИЧЕСКАЯ ОШИБКА: Деление на ноль из-за повреждения памяти")
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")


# Ошибка 2: Проблемы с диском (аппаратная ошибка HDD/SSD)
def simulate_disk_failure():
    """
    Симуляция аппаратной ошибки накопителя
    """
    print("\n=== Симуляция ошибки диска ===")

    try:
        # Попытка работы с файлом на повреждённом диске
        filename = "test_file.txt"

        # В реальной аппаратной ошибке:
        # - Диск возвращает ошибку чтения/записи
        # - Файловая система повреждена
        # - Bad sectors (битые сектора)

        # Записываем данные
        with open(filename, 'w') as f:
            f.write("Важные данные для сохранения\n")

        # Симуляция: диск "теряет" данные
        if random.random() < 0.001:
            print("⚡ АППАРАТНАЯ ОШИБКА: Диск вернул повреждённые данные")
            # В реальности: файл может быть пустым или содержать мусор

        # Читаем обратно
        with open(filename, 'r') as f:
            data = f.read()

        if not data or len(data) == 0:
            print("❌ ОШИБКА ДИСКА: Файл пустой или повреждён")
        else:
            print(f"Данные успешно прочитаны: {data[:30]}...")

        # Очистка
        os.remove(filename)

    except IOError as e:
        print(f"❌ Ошибка ввода-вывода (возможно аппаратная): {e}")
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")


# Ошибка 3: Проблемы с CPU (аппаратная ошибка процессора)
def simulate_cpu_issue():
    """
    Симуляция аппаратной ошибки процессора
    (неправильные вычисления на уровне CPU)
    """
    print("\n=== Симуляция ошибки CPU ===")

    try:
        # Простое вычисление, которое должно всегда давать одинаковый результат
        a = 123456789
        b = 987654321

        # Многократное вычисление
        for i in range(1000):
            result = a * b

            # Симуляция: процессор иногда даёт неверный результат
            if random.random() < 0.0001:  # Очень редкая ошибка
                wrong_result = result + random.randint(-1000, 1000)
                print(f"⚡ АППАРАТНАЯ ОШИБКА CPU: {a} * {b} = {wrong_result} (должно быть {result})")
                result = wrong_result  # Используем неверный результат

            # Проверяем вычисление другим способом
            if result != 121932631112635269:
                print(f"❌ НЕСООТВЕТСТВИЕ: CPU вычислил неправильно!")
                print(f"   Ожидалось: 121932631112635269")
                print(f"   Получено:  {result}")
                break

    except Exception as e:
        print(f"❌ Ошибка в вычислениях: {e}")

# 8. Программная ошибка

import os
import sys
import subprocess

# Ошибка 1: Использование Linux-специфичных путей
def list_root_directory():
    """
    Пытается получить список корневого каталога
    На Windows это вызовет ошибку или покажет другой диск
    """
    print("=== 1. Доступ к корневому каталогу ===")
    try:
        # На Linux: / - это корневая файловая система
        # На Windows: это не существует или указывает на текущий диск
        root_path = "/"
        contents = os.listdir(root_path)
        print(f"Содержимое {root_path}:")
        for item in contents[:5]:  # Покажем только первые 5 элементов
            print(f"  - {item}")
        if len(contents) > 5:
            print(f"  ... и ещё {len(contents) - 5} элементов")
        return True
    except FileNotFoundError:
        print(f"❌ ОШИБКА: Каталог {root_path} не найден (Windows поведение)")
        return False
    except PermissionError:
        print("❌ ОШИБКА: Нет прав доступа")
        return False


# Ошибка 2: Использование Linux-специфичных команд в subprocess
def check_system_info():
    """
    Использует Linux-команды для получения информации о системе
    """
    print("\n=== 2. Получение информации о системе ===")

    commands = [
        ["uname", "-a"],  # Только на Unix/Linux
        ["lsb_release", "-a"],  # Только на Linux (не на всех дистрибутивах)
        ["cat", "/etc/os-release"],  # Только на Linux
    ]

    for cmd in commands:
        try:
            print(f"\nВыполняем команду: {' '.join(cmd)}")
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=2
            )

            if result.returncode == 0:
                print("Результат:")
                print(result.stdout[:200])  # Ограничим вывод
            else:
                print(f"❌ Команда завершилась с кодом {result.returncode}")
                print(f"Ошибка: {result.stderr}")

        except FileNotFoundError:
            print(f"❌ КОМАНДА НЕ НАЙДЕНА: {' '.join(cmd)}")
            print("   Эта команда доступна только в Linux")
        except subprocess.TimeoutExpired:
            print("⚠️ Таймаут выполнения команды")
        except Exception as e:
            print(f"❌ Неожиданная ошибка: {type(e).__name__}: {e}")


# Ошибка 3: Использование Linux-специфичных функций os
def check_linux_specific_features():
    """
    Проверяет функции, которые работают только в Linux/Unix
    """
    print("\n=== 3. Linux-специфичные функции ===")

    tests = [
        ("os.getuid() - ID пользователя", lambda: os.getuid()),
        ("os.getgid() - ID группы", lambda: os.getgid()),
        ("os.getloadavg() - загрузка системы", lambda: os.getloadavg()),
        ("os.sched_getaffinity() - affinity процессора",
         lambda: os.sched_getaffinity(0) if hasattr(os, 'sched_getaffinity') else "Не поддерживается"),
    ]

    for test_name, test_func in tests:
        try:
            result = test_func()
            print(f"✓ {test_name}: {result}")
        except AttributeError:
            print(f"❌ {test_name}: Функция не существует в этой ОС")
        except Exception as e:
            print(f"❌ {test_name}: Ошибка {type(e).__name__}: {e}")

# 9. Ошибка пропусков

# Ошибка пропуска 1: Отсутствует инициализация переменной
def find_minimum(numbers):
    # ОШИБКА: Нет инициализации min_value
    # Должно быть: min_value = numbers[0] если numbers не пуст
    for num in numbers:
        if num < min_value:  # min_value не определена!
            min_value = num
    return min_value


# Ошибка пропуска 2: Отсутствует проверка на пустой список
def get_first_element(items):
    # ОШИБКА: Нет проверки, пуст ли список
    # Должно быть: if not items: return None
    return items[0]  # Может вызвать IndexError


# Ошибка пропуска 3: Отсутствует возврат значения
def process_data(data):
    result = []
    for item in data:
        if item > 0:
            result.append(item * 2)
        else:
            result.append(item)
    # ОШИБКА: Нет return statement!
    # Должно быть: return result
    # Функция вернёт None

# 10. Ошибка комиссии

# Ошибка комиссии 1: Неправильный оператор сравнения
def check_age(age):
    # ОШИБКА: Использован оператор присваивания (=) вместо сравнения (==)
    if age = 18:  # Должно быть: if age == 18:
        return "Совершеннолетний"
    else:
        return "Несовершеннолетний"


# Ошибка комиссии 2: Неправильный тип данных в операции
def calculate_average(numbers):
    total = 0
    count = 0

    # ОШИБКА: Смешение int и str в операции
    # total имеет тип int, но пытаемся сложить с str
    for num in numbers:
        total = total + str(num)  # Должно быть: total = total + num
        count += 1

    # ОШИБКА: Деление int на str
    average = total / str(count)  # Должно быть: total / count
    return average


# Ошибка комиссии 3: Неправильные операторы в логическом выражении
def is_valid_score(score):
    # ОШИБКА: Неправильные операторы сравнения
    # Должно быть: 0 <= score <= 100
    if score > 0 and score < 100:  # Пропущено = (должно быть >= и <=)
        return True
    else:
        return False