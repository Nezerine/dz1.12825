# Рекурсивные алгоритмы в Python

# Рекурсивные алгоритмы в Python - функции, которые в процессе выполнения вызывают самих себя.
# Ниже приведены несколько примеров рекурсивных алгоритмов:

# 1. Самая простая форма рекурсии: функция, которая выполняет только вызов себя же. (Стоит учесть, что у этой функции нету базового случая, так что она вызывается 1000 раз (до переполнения стака вызовов)):

# def RecursiveFunc():
#     RecursiveFunc()

# RecursiveFunc()

# 2. Нахождение факториала числа:

# def factorial(num):
#     if num <= 1:
#         return 1 # базовый случай рекурсии
#     else:
#         return num * factorial(num-1) # сама рекурсия: функция вызвала саму себя
    
# a = factorial(7)
# print(a)

# 3. Вывод чисел Фибоначчи:

# def fibonacci(num):
#     if num <= 1:
#         return num
#     else:
#         return fibonacci(num-1) + fibonacci(num-2)
    
# b = fibonacci(10)
# print(b)

# 4. Сумма чисел от 1 до n:

# def sum_to_n(n):
#     if n == 1:
#         return 1
#     else:
#         return n + sum_to_n(n-1)

# c = sum_to_n(8)
# print(c)

# 5. Рекурсивный алгоритм сортировки (Merge Sort):

# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     else:
#         middle = len(arr) // 2
#         left = merge_sort(arr[:middle])
#         right = merge_sort(arr[middle:])
#     return merge(left, right)

# def merge(left, right):
#     sorted = []
#     i = 0
#     j = 0

#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             sorted.append(left[i])
#             i += 1
#         elif right[j] < left[i]:
#             sorted.append(right[j])
#             j += 1
#     sorted.extend(left[i:])
#     sorted.extend(right[j:])
#     return sorted

# array = [45, 876, 123, 567, 34, 789, 234, 456, 678, 90, 345, 12, 901, 543, 76]
# sorted_array = merge_sort(array)
# print("Отсортированный массив:", sorted_array)