'''Программа'''

import random


def print_matrix(matrix):
    if not matrix:
        print("Массив пуст.")
        return
    for row in matrix:
        print(" | ".join(f"{x:4}" for x in row))

def create_manual(w, h):
    arr = []
    print("Ввод элементов (построчно):")
    for i in range(h):
        row = []
        for j in range(w):
            while True:
                try:
                    val = int(input(f"Элемент [{i}][{j}]: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Введите целое число.")
        arr.append(row)
    return arr

def create_auto(w, h):
    return [[random.randint(0, 100) for _ in range(w)] for _ in range(h)]

def input_size():
    while True:
        try:
            w = int(input("Введите ширину (столбцы): "))
            h = int(input("Введите высоту (строки): "))

            if w <= 0 or h <= 0:
                print("Размеры должны быть больше нуля.")
                continue

            return w, h

        except ValueError:
            print("Ошибка: введите целые числа.")

def func_5(matrix):
    """Вывести на экран элементы массива, кратные 5, и их индексы."""
    print("Элементы, кратные 5:")
    found = False
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] % 5 == 0:
                print(f"  [{i}][{j}] = {matrix[i][j]}")
                found = True
    if not found:
        print("  Таких элементов нет.")

def func_17(matrix):
    """Упорядочить по возрастанию элементы каждого столбца."""
    transposed = list(zip(*matrix))
    sorted_transposed = [sorted(col) for col in transposed]
    result = [list(row) for row in zip(*sorted_transposed)]
    print("Матрица с отсортированными столбцами:")
    print_matrix(result)
    return result

def func_24(matrix):
    """Найти номер строки и столбца максимального элемента."""
    max_val = max(max(row) for row in matrix)

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == max_val:
                print(f"Максимальный элемент: {max_val}")
                print(f"Его индексы: строка {i}, столбец {j}")
                return max_val, i, j


def func_28(matrix):
    """Найти все неповторяющиеся элементы двумерного массива."""
    flat_list = [item for sublist in matrix for item in sublist]
    counts = {}
    for x in flat_list:
        counts[x] = counts.get(x, 0) + 1

    uniques = [x for x, count in counts.items() if count == 1]
    print(f"Неповторяющиеся элементы: {uniques}")
    if not uniques:
        print("Таких элементов нет.")


def func_32(matrix):
    """Удалить строку и столбец с минимальным элементом."""

    if len(matrix) < 2 or len(matrix[0]) < 2:
        print("Матрица слишком маленькая для удаления.")
        return matrix

    min_val = matrix[0][0]
    min_row, min_col = 0, 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < min_val:
                min_val = matrix[i][j]
                min_row, min_col = i, j

    print(f"Минимальный элемент: {min_val}")

    result = [
        [matrix[i][j] for j in range(len(matrix[i])) if j != min_col]
        for i in range(len(matrix))
        if i != min_row
    ]

    print("Матрица после удаления:")
    print_matrix(result)

    return result


def main():
    matrix = []
    width, height = 0, 0

    while True:
        print("\n--- ГЛАВНОЕ МЕНЮ ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == '1':
            width, height = input_size()
            if width and height:
                print(f"Размер задан: {width}x{height}")
                matrix = []  # Сбрасываем старый массив

        elif choice == '2':
            if not width or not height:
                print("Сначала задайте размер массива (п. 1).")
                continue
            while True:
                print("\nСоздание массива:")
                print("1. Вручную")
                print("2. Автоматически")
                print("3. Назад")
                sub_choice = input("Выберите: ")

                if sub_choice == '1':
                    matrix = create_manual(width, height)
                    break
                elif sub_choice == '2':
                    matrix = create_auto(width, height)
                    print("Массив создан автоматически.")
                    break
                elif sub_choice == '3':
                    break
                else:
                    print("Неверный ввод.")

        elif choice == '3':
            if not matrix:
                print("Массив еще не создан.")
            else:
                print("\nТекущий массив:")
                print_matrix(matrix)

        elif choice == '4':
            if not matrix:
                print("Массив еще не создан.")
                continue

            while True:
                print("\n--- ФУНКЦИИ ---")
                print("5. Элементы, кратные 5, и их индексы")
                print("17. Сортировка элементов каждого столбца")
                print("24. Номер строки и столбца максимального элемента")
                print("28. Все неповторяющиеся элементы")
                print("32. Удалить строку и столбец с минимальным элементом")
                print("0. Назад")

                func_choice = input("Выберите функцию: ")

                if func_choice == '5':
                    func_5(matrix)
                elif func_choice == '17':
                    matrix = func_17(matrix)
                elif func_choice == '24':
                    func_24(matrix)
                elif func_choice == '28':
                    func_28(matrix)
                elif func_choice == '32':
                    matrix = func_32(matrix)
                    width -= 1
                    height -= 1
                elif func_choice == '0':
                    break
                else:
                    print("Такой функции нет.")
        elif choice == '5':
            print("Выход из программы.")
            break
        else:
            print("Неверный пункт меню.")

if __name__ == "__main__":
    main()
