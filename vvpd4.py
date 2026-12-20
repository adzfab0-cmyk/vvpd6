"""Работа с двумерным массивом: ввод, создание, просмотр и обработка."""

import numpy as np


def get_size():
    """Запросить у пользователя ширину и высоту массива."""
    print("Введите ширину и высоту массива через пробел:")
    while True:
        try:
            width, height = map(int, input().split())
        except ValueError:
            print("Ошибка: введите два целых числа через пробел.")
            continue
        if width > 0 and height > 0:
            break
        print("Ошибка: размеры должны быть положительными.")
    return width, height


def fill_manually(width, height):
    """Заполнить массив числами, введёнными вручную."""
    arr = np.zeros((height, width), dtype=int)
    for i in range(height):
        for j in range(width):
            while True:
                try:
                    arr[i][j] = int(input(f"Введите элемент под индексом [{i}],[{j}]: "))
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")
    print("Массив создан")
    return arr


def fill_randomly(width, height):
    """Заполнить массив случайными числами от 0 до 100."""
    arr = np.random.randint(0, 101, size=(height, width))
    print("Массив создан")
    return arr


def print_row_col_sums(arr):
    """Вывести сумму элементов каждой строки и каждого столбца."""
    for number, row in enumerate(arr, start=1):
        print(f"Сумма {number} строки равна {np.sum(row)}")
    for number, col_sum in enumerate(np.sum(arr, axis=0), start=1):
        print(f"Сумма {number} столбца равна {col_sum}")


def print_sum_above_diagonal(arr):
    """Вывести сумму элементов выше главной диагонали."""
    total = np.triu(arr, k=1).sum()
    print(f"Сумма элементов выше главной диагонали: {total}")


def print_positive_above_diagonal(arr):
    """Вывести количество положительных элементов выше главной диагонали."""
    count = np.count_nonzero(np.triu(arr, k=1) > 0)
    print(f"Количество положительных элементов массива, расположенных выше главной диагонали: {count}")


def print_sorted_columns(arr):
    """Вывести матрицу с упорядоченными по возрастанию столбцами."""
    sorted_arr = np.sort(arr, axis=0)
    print("Матрица c упорядоченными по возрастанию элементами каждого столбца:")
    print(sorted_arr)


def print_max_sum_row(arr):
    """Вывести номер строки с наибольшей суммой элементов."""
    sums = [(int(np.sum(row)), number) for number, row in enumerate(arr, start=1)]
    print(f"Строка с наибольшей суммой элементов: {max(sums)[1]}")


def functions_menu(arr):
    """Показать меню функций и выполнить выбранную."""
    print("a - 6) Вычислите сумму элементов каждого столбца и строки")
    print("b - 9) Вычислить сумму элементов массива, расположенных выше главной диагонали")
    print("c - 12) Найти количество положительных элементов массива, расположенных выше главной диагонали")
    print("d - 17) Составьте программу, упорядочивающую по возрастанию элементы каждого столбца матрицы размером m*n")
    print("e - 20) Найти строку с наибольшей суммой элементов")
    actions = {
        "a": print_row_col_sums,
        "b": print_sum_above_diagonal,
        "c": print_positive_above_diagonal,
        "d": print_sorted_columns,
        "e": print_max_sum_row,
    }
    choice = input("Выберите действие: ")
    if choice in actions:
        actions[choice](arr)
    while input("Введите 0, чтобы вернуться назад: ") != "0":
        pass


def create_array_menu(width, height):
    """Меню создания массива. Возвращает массив или None."""
    print("1 - Вручную")
    print("2 - Автоматически (случайные числа от 0 до 100)")
    print("0 - Назад")
    choice = input("Выберите действие: ")
    if choice == "1":
        return fill_manually(width, height)
    if choice == "2":
        return fill_randomly(width, height)
    return None


def main():
    """Главное меню программы."""
    width, height = 0, 0
    arr = None
    while True:
        print("меню!")
        print("1 - Ввод размера массива")
        print("2 - Создание массива")
        print("3 - Просмотр созданного массива")
        print("4 - Выполнение функций")
        print("5 - Выход")

        choice = input("Выберите действие: ")
        if choice == "5":
            break
        elif choice == "1":
            width, height = get_size()
            arr = None
        elif choice == "2":
            if width == 0 or height == 0:
                print("Сначала введите размер массива в пункте 1")
                continue
            created = create_array_menu(width, height)
            if created is not None:
                arr = created
        elif choice == "3":
            if arr is None:
                print("Сначала заполните массив в пункте 2")
                continue
            print("Массив:")
            print(arr)
        elif choice == "4":
            if arr is None:
                print("Сначала заполните массив в пункте 2")
                continue
            functions_menu(arr)


if __name__ == "__main__":
    main()