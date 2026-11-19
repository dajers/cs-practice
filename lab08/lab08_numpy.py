import numpy as np


hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1) 
identity = np.eye(3)


print("Задание 1")
print("hours =", hours)
print("hours.shape =", hours.shape)
print("hours.ndim  =", hours.ndim)
print("hours.size  =", hours.size)
print("hours.dtype =", hours.dtype)
print("line =", line)
print("zeros =", zeros)
print("unknown_table =\n", unknown_table)
print("identity =\n", identity)


print("Задание 2")
print("Третий элемент:        ", hours[2])
print("Последний элемент:     ", hours[-1])
print("Элементы 2–5:          ", hours[2:6])
print("Каждый второй:         ", hours[::2])
print("В обратном порядке:    ", hours[::-1])


print("Задание 3")
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print("shape =", temperatures.shape)
print("ndim  =", temperatures.ndim)
print("size  =", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:        ", temperatures[0])
print("Последний столбец:    ", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
central = temperatures[:2, 1:3]
print("Центральный фрагмент 2×2:\n", central)
print("Форма центрального фрагмента:", central.shape)


matrix = np.arange(1, 26).reshape(5, 5)
print("Задание 4")
print("matrix =\n", matrix)
firstThree = matrix[:3]
print("\nПервые три строки:\n", firstThree, "\nshape =", firstThree.shape)
lastTwo = matrix[-2:]
print("\nПоследние две строки:\n", lastTwo, "\nshape =", lastTwo.shape)
firstTwoCols = matrix[:, :2]
print("\nПервые два столбца:\n", firstTwoCols, "\nshape =", firstTwoCols.shape)
middle = matrix[1:4, 2:5]
print("\nСтроки 1–3, столбцы 2–4:\n", middle, "\nshape =", middle.shape)
corner = matrix[-2:, -2:]
print("\nПравый нижний угол 2×2:\n", corner, "\nshape =", corner.shape)


print("\nЗадание 5")
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
# .copy() нужен чтобы не менять оригинальный hours:
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours =", changed_hours)
print("hours (исходный) =", hours)
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("\nchanged_matrix =\n", changed_matrix)
print("matrix (исходная) =\n", matrix)


print("\n=== Задание 6 ===")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T
print("numbers.shape     =", numbers.shape)
print("table.shape       =", table.shape)
print("transposed.shape  =", transposed.shape)
# reshape(3, 4) работает, потому что 3*4 = 12 равно числу элементов.
# reshape(5, 3) вызвал бы ошибку 5*3 = 15 а элементов 12 => ошибка
print("table =\n", table)
print("transposed =\n", transposed)
