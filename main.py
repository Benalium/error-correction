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
    # Исправлено: теперь рекурсия конечная
    def recursive_function(n, limit=1000):
        if n <= 0 or n > limit:  # Добавлено ограничение
            return 0
        return recursive_function(n - 1, limit) + 1  # Уменьшаем n

    try:
        result = recursive_function(1000)  # Разумное значение
        print(f"Результат рекурсии: {result}")
    except RecursionError as e:
        print(f"Ошибка переполнения стека: {e}")


def list_overflow_example():
    # Исправлено: уменьшен размер списка до безопасного
    try:
        huge_list = [0] * (10**6)  # 1 миллион элементов вместо миллиарда
        print(f"Размер списка: {len(huge_list)}")
    except MemoryError as e:
        print(f"Ошибка переполнения памяти: {e}")


def string_concatenation_overflow():
    # Исправлено: используем список и join для эффективности
    try:
        parts = []  # Используем список вместо строки
        for i in range(10**5):  # Уменьшено количество итераций
            parts.append(str(i))
            if len(parts) > 10**4:
                break
        result = ''.join(parts)  # Одна конкатенация в конце
        print(f"Длина строки: {len(result)} символов")
    except MemoryError as e:
        print(f"Ошибка переполнения памяти при конкатенации: {e}")

# 6. Ошибка синхронизации

import threading
import time

# Исправление: добавляем блокировку для синхронизации
balance = 100
balance_lock = threading.Lock()

# Ошибка синхронизации 1: Race condition (исправлено)
def withdraw_with_sync(amount):
    global balance
    # Исправлено: добавляем блокировку для синхронизации доступа
    with balance_lock:
        current_balance = balance
        time.sleep(0.001)  # Имитация задержки
        balance = current_balance - amount
        print(f"Снято {amount}, баланс: {balance}")


# Ошибка синхронизации 2: Deadlock (исправлено)
def transfer_money_fixed(account_from, account_to, amount):
    # Исправлено: захватываем блокировки в одинаковом порядке
    # Сортируем блокировки по ID, чтобы всегда захватывать в одном порядке
    lock1 = account_from.lock
    lock2 = account_to.lock

    # Всегда захватываем блокировки в порядке возрастания ID
    first_lock = lock1 if id(lock1) < id(lock2) else lock2
    second_lock = lock2 if id(lock1) < id(lock2) else lock1

    with first_lock:
        time.sleep(0.01)
        with second_lock:
            if account_from.balance >= amount:
                account_from.balance -= amount
                account_to.balance += amount
                print(f"Переведено {amount}")
            else:
                print("Недостаточно средств")


# Ошибка синхронизации 3: Livelock (исправлено)
def livelock_fixed():
    person_a_has_knife = True
    person_b_has_fork = True
    lock = threading.Lock()

    def person_a():
        nonlocal person_a_has_knife, person_b_has_fork
        attempts = 0
        while attempts < 10:  # Ограничиваем попытки
            # Исправлено: захватываем блокировку перед изменением
            with lock:
                if person_a_has_knife and person_b_has_fork:
                    # Пробуем захватить оба ресурса
                    person_a_has_knife = False
                    time.sleep(0.01)
                    if not person_b_has_fork:  # Если вилка свободна
                        print("Персона A: ем!")
                        person_a_has_knife = True  # Возвращаем нож
                        break
                    else:
                        # Возвращаем нож и ждём
                        person_a_has_knife = True
            attempts += 1
            time.sleep(0.01)

    def person_b():
        nonlocal person_a_has_knife, person_b_has_fork
        attempts = 0
        while attempts < 10:  # Ограничиваем попытки
            # Исправлено: захватываем блокировку перед изменением
            with lock:
                if person_a_has_knife and person_b_has_fork:
                    # Пробуем захватить оба ресурса
                    person_b_has_fork = False
                    time.sleep(0.01)
                    if not person_a_has_knife:  # Если нож свободен
                        print("Персона B: ем!")
                        person_b_has_fork = True  # Возвращаем вилку
                        break
                    else:
                        # Возвращаем вилку и ждём
                        person_b_has_fork = True
            attempts += 1
            time.sleep(0.01)


# 7. Аппаратная ошибка

import os
import sys
import ctypes
import random
import time

# Ошибка 1: Проблемы с памятью (исправлено - добавлены проверки и обработка)
def simulate_memory_corruption():
    """
    Симуляция аппаратной ошибки в оперативной памяти с обработкой
    """
    print("=== Симуляция ошибки памяти (с защитой) ===")

    try:
        # Добавляем проверку целостности данных
        original_data = 42
        important_data = original_data
        print(f"Исходное значение: {important_data}")

        # Сохраняем контрольную сумму
        original_hash = hashlib.md5(str(original_data).encode()).hexdigest()

        # Симуляция: проверяем целостность перед использованием
        if random.random() < 0.001:  # 0.1% шанс "аппаратного сбоя"
            # Имитируем повреждение, но с возможностью восстановления
            corrupted = important_data ^ (1 << random.randint(0, 31))
            print(f"⚠️ ОБНАРУЖЕНО ПОВРЕЖДЕНИЕ: {important_data} -> {corrupted}")

            # Проверяем контрольную сумму
            current_hash = hashlib.md5(str(corrupted).encode()).hexdigest()
            if current_hash != original_hash:
                print("🛡️ ЗАЩИТА: Обнаружено изменение данных!")
                # Восстанавливаем исходное значение
                important_data = original_data
                print(f"✅ Данные восстановлены: {important_data}")
            else:
                important_data = corrupted
        else:
            print("✅ Данные целостны")

        # Безопасное деление с проверкой
        if important_data != 0:
            result = 100 / important_data
            print(f"Результат вычисления: {result}")
        else:
            print("⚠️ Деление на ноль предотвращено")

    except Exception as e:
        print(f"❌ Ошибка: {e}")


# Ошибка 2: Проблемы с диском (исправлено - добавлены проверки и восстановление)
def simulate_disk_failure():
    """
    Симуляция аппаратной ошибки накопителя с обработкой
    """
    print("\n=== Симуляция ошибки диска (с защитой) ===")

    filename = "test_file.txt"
    backup_filename = "test_file_backup.txt"

    try:
        # Данные для записи
        important_data = "Важные данные для сохранения\n"

        # Добавляем контрольную сумму к данным
        data_hash = hashlib.md5(important_data.encode()).hexdigest()
        data_with_hash = f"{data_hash}:{important_data}"

        # Записываем с проверкой
        print("Запись данных с контрольной суммой...")
        with open(filename, 'w') as f:
            f.write(data_with_hash)

        # Создаём резервную копию
        with open(backup_filename, 'w') as f:
            f.write(data_with_hash)
        print("✅ Резервная копия создана")

        # Симуляция ошибки диска
        if random.random() < 0.001:
            print("⚡ АППАРАТНАЯ ОШИБКА: Попытка повреждения данных")
            # Повреждаем основной файл
            with open(filename, 'w') as f:
                f.write("ПОВРЕЖДЁННЫЕ ДАННЫЕ!!!")

        # Чтение с проверкой целостности
        print("\nЧтение данных...")
        try:
            with open(filename, 'r') as f:
                content = f.read().strip()

            # Проверяем контрольную сумму
            if ':' in content:
                stored_hash, stored_data = content.split(':', 1)
                current_hash = hashlib.md5(stored_data.encode()).hexdigest()

                if stored_hash == current_hash:
                    print(f"✅ Данные целостны: {stored_data[:30]}...")
                else:
                    print("❌ ОБНАРУЖЕНО ПОВРЕЖДЕНИЕ ДАННЫХ!")
                    # Пытаемся восстановить из резервной копии
                    print("🔄 Восстановление из резервной копии...")
                    with open(backup_filename, 'r') as bf:
                        backup_content = bf.read().strip()
                        backup_hash, backup_data = backup_content.split(':', 1)
                        print(f"✅ Данные восстановлены: {backup_data[:30]}...")
            else:
                print("❌ Файл повреждён (нет контрольной суммы)")

        except FileNotFoundError:
            print("❌ Файл не найден")

    except IOError as e:
        print(f"❌ Ошибка ввода-вывода: {e}")
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")
    finally:
        # Очистка
        for f in [filename, backup_filename]:
            if os.path.exists(f):
                os.remove(f)
        print("🧹 Временные файлы удалены")


# Ошибка 3: Проблемы с CPU (исправлено - добавлены проверки и повторные вычисления)
def simulate_cpu_issue():
    """
    Симуляция аппаратной ошибки процессора с обнаружением и коррекцией
    """
    print("\n=== Симуляция ошибки CPU (с защитой) ===")

    try:
        a = 123456789
        b = 987654321
        expected = 121932631112635269

        print(f"Вычисление: {a} * {b}")
        print(f"Ожидаемый результат: {expected}")

        for i in range(10):  # Уменьшено для демонстрации
            # Вычисляем несколько раз для проверки
            results = []
            for _ in range(3):  # Тройное вычисление для надёжности
                result = a * b
                results.append(result)

            # Проверяем согласованность результатов
            if all(r == results[0] for r in results):
                # Все результаты одинаковы
                if results[0] == expected:
                    print(f"✅ Попытка {i+1}: вычисление корректно")
                else:
                    # Систематическая ошибка
                    print(f"⚠️ Попытка {i+1}: систематическая ошибка CPU")
                    print(f"   Получено: {results[0]}")
                    print(f"   Ожидалось: {expected}")
            else:
                # Несогласованные результаты - возможно аппаратная ошибка
                print(f"⚡ Попытка {i+1}: НЕСОГЛАСОВАННЫЕ РЕЗУЛЬТАТЫ!")
                for j, r in enumerate(results):
                    print(f"   Вычисление {j+1}: {r}")

                # Используем мажоритарное голосование для коррекции
                from collections import Counter
                correct_result = Counter(results).most_common(1)[0][0]
                print(f"🛡️ Коррекция: выбрано значение {correct_result}")

            # Имитация случайной ошибки CPU
            if random.random() < 0.1:  # 10% шанс для демонстрации
                print("⚡ Имитация случайного сбоя CPU...")
                time.sleep(0.1)

    except Exception as e:
        print(f"❌ Ошибка в вычислениях: {e}")

# 8. Программная ошибка

import os
import sys
import subprocess

# Ошибка 1: Использование Linux-специфичных путей (ИСПРАВЛЕНО)
def list_root_directory():
    """
    Получает список корневого каталога с учётом платформы
    """
    print("=== 1. Доступ к корневому каталогу ===")
    try:
        # Исправлено: определяем корневой путь в зависимости от ОС
        if platform.system() == "Windows":
            # На Windows используем диск C:\
            root_path = "C:\\"
        elif platform.system() == "Darwin":  # macOS
            root_path = "/"
        else:  # Linux и другие Unix
            root_path = "/"

        print(f"Платформа: {platform.system()}")
        print(f"Корневой путь: {root_path}")

        contents = os.listdir(root_path)
        print(f"Содержимое {root_path}:")
        for item in contents[:5]:
            print(f"  - {item}")
        if len(contents) > 5:
            print(f"  ... и ещё {len(contents) - 5} элементов")
        return True

    except FileNotFoundError:
        print(f"❌ ОШИБКА: Каталог {root_path} не найден")
        # Пробуем альтернативный путь для Windows
        if platform.system() == "Windows":
            try:
                root_path = os.environ.get('SystemDrive', 'C:') + '\\'
                print(f"Пробуем системный диск: {root_path}")
                contents = os.listdir(root_path)
                print(f"Содержимое {root_path}:")
                for item in contents[:5]:
                    print(f"  - {item}")
                return True
            except:
                pass
        return False
    except PermissionError:
        print("❌ ОШИБКА: Нет прав доступа")
        return False


# Ошибка 2: Использование Linux-специфичных команд (ИСПРАВЛЕНО)
def check_system_info():
    """
    Получает информацию о системе с учётом платформы
    """
    print("\n=== 2. Получение информации о системе ===")

    # Исправлено: определяем команды в зависимости от ОС
    system = platform.system()

    if system == "Windows":
        commands = [
            ["ver"],  # Версия Windows
            ["systeminfo"],  # Информация о системе
            ["wmic", "os", "get", "caption"],  # Название ОС
        ]
        shell_needed = True  # На Windows нужен shell для некоторых команд
    elif system == "Darwin":  # macOS
        commands = [
            ["sw_vers"],  # Версия macOS
            ["system_profiler", "SPSoftwareDataType"],  # Информация о ПО
            ["uname", "-a"],  # Информация о ядре
        ]
        shell_needed = False
    else:  # Linux
        commands = [
            ["uname", "-a"],
            ["cat", "/etc/os-release"],
            ["lsb_release", "-a"],
        ]
        shell_needed = False

    for cmd in commands:
        try:
            print(f"\nВыполняем команду: {' '.join(cmd)}")

            # Исправлено: добавляем shell=True для Windows
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=5,
                shell=shell_needed
            )

            if result.returncode == 0:
                output = result.stdout.strip()
                if output:
                    print("Результат:")
                    # Показываем первые несколько строк
                    lines = output.split('\n')
                    for line in lines[:3]:
                        print(f"  {line[:100]}")
                    if len(lines) > 3:
                        print(f"  ... и ещё {len(lines) - 3} строк")
                else:
                    print("Команда выполнена, но вывод пуст")
            else:
                print(f"⚠️ Команда завершилась с кодом {result.returncode}")
                if result.stderr:
                    print(f"Ошибка: {result.stderr[:100]}")

        except FileNotFoundError:
            print(f"❌ КОМАНДА НЕ НАЙДЕНА: {' '.join(cmd)}")
            print(f"   Эта команда не поддерживается на {system}")
        except subprocess.TimeoutExpired:
            print("⚠️ Таймаут выполнения команды")
        except Exception as e:
            print(f"❌ Неожиданная ошибка: {type(e).__name__}: {e}")


# Ошибка 3: Использование Linux-специфичных функций os (ИСПРАВЛЕНО)
def check_system_features():
    """
    Проверяет функции ОС с учётом платформы
    """
    print("\n=== 3. Проверка системных функций ===")

    system = platform.system()
    print(f"Текущая ОС: {system}")
    print(f"Версия Python: {sys.version}")

    # Исправлено: проверяем наличие функций перед использованием
    tests = []

    # Информация о пользователе (кросс-платформенно)
    tests.append(("Текущий пользователь",
                  lambda: os.getenv('USERNAME') or os.getenv('USER') or 'Неизвестно'))

    # ID пользователя (только Unix)
    if hasattr(os, 'getuid'):
        tests.append(("os.getuid() - ID пользователя (Unix)",
                      lambda: os.getuid()))
    else:
        tests.append(("os.getuid() - ID пользователя",
                      lambda: "Не поддерживается на Windows"))

    # ID группы (только Unix)
    if hasattr(os, 'getgid'):
        tests.append(("os.getgid() - ID группы (Unix)",
                      lambda: os.getgid()))
    else:
        tests.append(("os.getgid() - ID группы",
                      lambda: "Не поддерживается на Windows"))

    # Загрузка системы (только Unix)
    if hasattr(os, 'getloadavg'):
        try:
            loadavg = os.getloadavg()
            tests.append(("os.getloadavg() - загрузка системы",
                          lambda: f"{loadavg[0]:.2f}, {loadavg[1]:.2f}, {loadavg[2]:.2f}"))
        except:
            tests.append(("os.getloadavg() - загрузка системы",
                          lambda: "Недоступно"))
    else:
        tests.append(("os.getloadavg() - загрузка системы",
                      lambda: "Не поддерживается на Windows"))

    # Информация о CPU (кросс-платформенно)
    tests.append(("Количество CPU",
                  lambda: os.cpu_count()))

    # Информация о платформе
    tests.append(("Архитектура",
                  lambda: platform.machine()))

    tests.append(("Имя хоста",
                  lambda: platform.node()))

    tests.append(("Версия ОС",
                  lambda: platform.version()))

    # Выполняем тесты
    for test_name, test_func in tests:
        try:
            result = test_func()
            print(f"✓ {test_name}: {result}")
        except Exception as e:
            print(f"❌ {test_name}: Ошибка {type(e).__name__}: {e}")

# 9. Ошибка пропусков

# Ошибка пропуска 1: Отсутствует инициализация переменной (ИСПРАВЛЕНО)
def find_minimum(numbers):
    """
    Находит минимальное число в списке
    """
    # ИСПРАВЛЕНО: Добавлена проверка на пустой список и инициализация
    if not numbers:
        return None

    # ИСПРАВЛЕНО: Инициализируем min_value первым элементом списка
    min_value = numbers[0]

    for num in numbers:
        if num < min_value:
            min_value = num

    return min_value


# Ошибка пропуска 2: Отсутствует проверка на пустой список (ИСПРАВЛЕНО)
def get_first_element(items):
    """
    Возвращает первый элемент списка
    """
    # ИСПРАВЛЕНО: Добавлена проверка на пустой список
    if not items:
        print("⚠️ Внимание: список пуст")
        return None

    return items[0]


# Ошибка пропуска 3: Отсутствует возврат значения (ИСПРАВЛЕНО)
def process_data(data):
    """
    Обрабатывает данные: положительные числа умножает на 2, остальные оставляет как есть
    """
    result = []

    # ИСПРАВЛЕНО: Добавлена проверка на входные данные
    if data is None:
        print("⚠️ Внимание: получен None вместо списка")
        return []

    for item in data:
        if item > 0:
            result.append(item * 2)
        else:
            result.append(item)

    # ИСПРАВЛЕНО: Добавлен return
    return result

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