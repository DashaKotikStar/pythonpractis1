# ------------------------------------------------------------#
# ЗАДАНИЕ 1: Вывод цитаты Билла Гейтса
# ------------------------------------------------------------

def print_quote():
    print(f'"Don`t compare yourself with anyone in this world...if you do so, you are insulting \n yourself." \n Bill Gates')

# ------------------------------------------------------------#
# ЗАДАНИЕ 2: Вывод чётных чисел в диапазоне
# ------------------------------------------------------------

def print_even_numbers(start, end):
    if start > end:
        start, end = end, start  # Меняем местами для корректного диапазона

    even_numbers = []
    for num in range(start, end + 1):
        if num % 2 == 0:
            even_numbers.append(str(num))

    if even_numbers:
        print(", ".join(even_numbers))
    else:
        print("Чётных чисел в указанном диапазоне нет.")

# ------------------------------------------------------------#
# ЗАДАНИЕ 3: Рисование квадрата (заполненный или пустой)
# ------------------------------------------------------------

def draw_square(side_length, symbol, filled=True):
    """
    Рисует квадрат из символа.
    :param side_length: длина стороны квадрата (целое число)
    :param symbol: символ для рисования
    :param filled: True — заполненный квадрат, False — пустой
    """
    if side_length <= 0:
        print("Ошибка: длина стороны должна быть положительным целым числом.")
        return

    if filled:
        for _ in range(side_length):
            print(symbol * side_length)
    else:
        if side_length == 1:
            print(symbol)
        else:
            print(symbol * side_length)  # Верхняя грань
            for _ in range(side_length - 2):
                print(symbol + ' ' * (side_length - 2) + symbol)  # Средние строки
            print(symbol * side_length)  # Нижняя грань

# ------------------------------------------------------------#
# ОСНОВНАЯ ЧАСТЬ ПРОГРАММЫ
# ------------------------------------------------------------

print("=" * 60)
print("ЗАДАНИЕ 1:")
print("=" * 60)
print_quote()

print("\n" + "=" * 60)
print("ЗАДАНИЕ 2:")
print("=" * 60)
print_even_numbers(1, 10)
print_even_numbers(10, 1)  # Проверка обратного порядка
print_even_numbers(2, 4)   # Минимальный диапазон
print_even_numbers(7, 9)   # Диапазон без чётных
print_even_numbers(5, 5)   # Одно число, нечётное

print("\n" + "=" * 60)
print("ЗАДАНИЕ 3:")
print("=" * 60)

print("Заполненный квадрат (5×5, символ '*'):")
draw_square(5, '*', filled=True)

print("\nПустой квадрат (5×5, символ '#'):")
draw_square(5, '#', filled=False)

print("\nКвадрат 1×1 (пустой):")
draw_square(1, '@', filled=False)

print("\nКвадрат 3×3 (заполненный, символ 'X'):")
draw_square(3, 'X', filled=True)

print("\nКвадрат 2×2 (пустой):")
draw_square(2, 'O', filled=False)

print("\nОшибка: сторона <= 0:")
draw_square(0, '!', filled=True)