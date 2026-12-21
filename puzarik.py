import random # модуль для генерации случайных чисел
import time   # модуль для замера времени
def make_data(): # функция, которая делает все тестовые наборы
    random.seed(42) # фиксируем seed, чтобы анные были одинаковые
    BASE = [random.randint(0, 9999) for _ in range(5000)] # 5000 случайных чисел от 0 до 9999
    DATA = {} # пустой словарь, сюда положим все наборы
    DATA["A_random"] = BASE.copy() # A: просто случайный массив 
    DATA["B_sorted"] = sorted(BASE) # B: отсортированный по возрастанию
    DATA["C_reverse"] = sorted(BASE, reverse=True) # C отсортированный по убыванию
    DATA["E_dups"] = [random.randint(0, 49) for _ in range(5000)] # E 5000 чисел, но всего 50 уникальных
    D = sorted(BASE) # D начинаем с отсортированного массива
    for _ in range(50):# цикл повторяется 50 раз
        i = random.randint(0, len(D) - 2) 
        D[i], D[i + 1] = D[i + 1], D[i] # меняем местами 
    DATA["D_nearly"] = D # кладём D в словарь
    return DATA  # возвращаем все наборы
def bubble_sort(a):  #пузырьковая сортировка
    arr = a.copy() # копия, чтобы исходный список не испортился
    n = len(arr) # длина массива
    cmp_count = 0  # счётчик сравнений
    swap_count = 0 # счётчик обменов
    for i in range(n - 1): # внешний цикл  n-1 проходов
        for j in range(n - 1 - i): # внутренний цикл  идёт до конца неотсортированной части
            cmp_count += 1 # одно сравнение — плюсуем
            if arr[j] > arr[j + 1]: # если левый больше правого — надо поменять
                arr[j], arr[j + 1] = arr[j + 1], arr[j] # меняем местами через кортеж
                swap_count += 1 # плюсуем обмен
    return arr, cmp_count, swap_count # возвращаем результат и оба счётчика
def bubble_sort_flag(a): # модификация 1 флаг 
    arr = a.copy()  # копия массива
    n = len(arr) # длина
    cmp_count = 0 # счётчик сравнений
    swap_count = 0 # счётчик обменов
    for i in range(n - 1): # внешний цикл
        swapped = False # флаг был ли обмен на этом проходе
        for j in range(n - 1 - i): # внутренний цикл
            cmp_count += 1 # плюсуем сравнение
            if arr[j] > arr[j + 1]: # если надо поменять
                arr[j], arr[j + 1] = arr[j + 1], arr[j] # меняем
                swap_count += 1  # плюсуем обмен
def bubble_sort_bound(a): # модификация граница последнего обмена
    arr = a.copy() # копия
    n = len(arr)  # длина
    cmp_count = 0  # счётчик сравнений
    swap_count = 0 # счётчик обменов
    end = n - 1   #  идёт проход 
    while end > 0: # сортировать
        last = 0 # позиция последнего обмена на этом проходе
        for j in range(end):  # идёт только до end
            cmp_count += 1  # плюсуем сравнение
            if arr[j] > arr[j + 1]: # если надо поменять
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # меняем
                swap_count += 1 # плюсует обмен
                last = j  # позиция этого обмена
        end = last  # всё правее last 
    return arr, cmp_count, swap_count  # возвращаем результат
def shaker_sort(a):  # модификация шейкерная 
    arr = a.copy()  # копия
    n = len(arr) # длина
    cmp_count = 0 # счётчик сравнений
    swap_count = 0 # счётчик обменов
    left = 0    # левая граница не отсортированного
    right = n - 1   # правая граница
    while left < right:   # пока границы не сошлись
        for j in range(left, right):  # проход слева направо
            cmp_count += 1   # плюсуем сравнение
            if arr[j] > arr[j + 1]: # если надо поменять
                arr[j], arr[j + 1] = arr[j + 1], arr[j] # меняем
                swap_count += 1  # плюсуем обмен
        right -= 1  # правый элемент встал на место
        for j in range(right, left, -1):  # проход справа налево
            cmp_count += 1   # плюсует сравнение
            if arr[j - 1] > arr[j]: # если левый больше правого
                arr[j - 1], arr[j] = arr[j], arr[j - 1]   # меняем
                swap_count += 1 # плюсуем обмен
        left += 1  # левый элемент встал на место
    return arr, cmp_count, swap_count  # возвращаем результат
def counting_sort(a):# модификация сортировка подсчётом
    arr = a.copy() # копия
    n = len(arr) # длина
    if n == 0: # если пустой массив
        return arr, 0, 0 # возвращаем пустой и нули
    mn = min(arr)  # минимум массива
    mx = max(arr) # максимум массива
    cmp_count = 2 * n  #  считает min+max это 2 прохода по n
    swap_count = 0    # обменов нет, мы просто перезаписываем
    k = mx - mn + 1  # сколько корзин нужно 
    cnt = [0] * k # массив счётчиков, все нули
    for x in arr: # идём по всем элементам
        cnt[x - mn] += 1   # увеличиваем счётчик для этого значения
    pos = 0   # куда будем писать в arr
    for v in range(k): # идёт по всем возможным значениям по порядку
        for _ in range(cnt[v]):  # столько раз, сколько встретилось
            arr[pos] = v # пишем значение
            pos += 1  # сдвигаем позицию
    return arr, cmp_count, swap_count  # возвращаем результат
def run(func, arr): # запустить сортировку и замерить время
    t0 = time.perf_counter() # время до запуска
    res, c, s = func(arr)  # запускаем сортировку, получаем результат и счётчики
    t1 = time.perf_counter()  # время после
    return res, c, s, t1 - t0 # возвращаем всё вместе с разницей времени
def main():  # главная функция — печатает всё
    DATA = make_data()  # делаем данные

    print("=" * 78)  # разделитель
    print("ПРОВЕРКА КОРРЕКТНОСТИ БАЗОВОЙ СОРТИРОВКИ")  # заголовок
    print("=" * 78)  # разделитель

    for name, arr in DATA.items(): # идём по всем наборам
        res, c, s = bubble_sort(arr)  # запускает базовую сортировку
        ok = (res == sorted(arr))  # сверяем с питоновским sorted 
        print(f"  {name:10s}  ok={ok}   cmp={c:<10d}  swap={s}") # проверку и счётчики

    print() # пустая строка
    print("=" * 78)  # разделитель
    print("ИТОГОВАЯ ТАБЛИЦА: cmp / swap / время")   # заголовок
    print("=" * 78)  # разделитель

    funcs = [   # список всех версий, которые будем гонять
        ("base",     bubble_sort),   # базовая
        ("flag",     bubble_sort_flag), # с флагом
        ("bound",    bubble_sort_bound), # с границей
        ("shaker",   shaker_sort), # шейкер
        ("counting", counting_sort),  # подсчётом
    ]

    header = f"{'набор':10s} | " + " | ".join(f"{f[0]:>22s}" for f in funcs)  # шапка таблицы
    print(header) # печатаем заголовок
    print("-" * len(header))  # линия под заголовком

    for name, arr in DATA.items():  # идём по всем наборам
        row = f"{name:10s} | " # начало строки — название набора
        parts = [] # сюда соберём ячейки
        for fname, func in funcs:  # для каждой версии сортировки
            res, c, s, t = run(func, arr)  # запускаем и получаем cmp, swap, время
            parts.append(f"{c:>9d}/{s:>9d}/{t:>6.3f}")  # форматируем ячейку cmp/swap/время
        print(row + " | ".join(parts))  # печатаем всю строку

    print()                                                            # пустая строка
    print("Формат ячейки: cmp / swap / время_в_секундах") # подсказка

if __name__ == "__main__":   # это чтобы файл запускался как программа
 main() # вызываем главную функцию swa
