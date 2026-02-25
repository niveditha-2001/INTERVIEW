# # 1.Reverse the string without using built-in methods and loops
# s=input('enter the string')
# print(s[::-1])
# res=''
# for i in s:
#     res=i+res
# print(res)

# def reverse_string(s):
#     # Base condition
#     if s == "":
#         return s
#     # Recursive case
#     return reverse_string(s[1:]) + s[0]
# print(reverse_string('apple'))

# 2.Reverse the string Ex: "Test Case" ---> "Case Test"
# s="Test case"
# l=s.split()
# r1=l[::-1]
# res=' '.join(r1)
# print(res)

# 3. Sort the list without built in method
# Bubble sort repeatedly compares adjacent elements
# and swaps them if they are in the wrong order.
# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             # Swap if the element is greater than next element
#             if arr[j] > arr[j + 1]:
#                 temp = arr[j]
#                 arr[j] = arr[j + 1]
#                 arr[j + 1] = temp
#     return arr
# print(bubble_sort([5, 2, 9, 1, 7]))

# # Which sorting technique is best and write the logic --> mention time complexity
# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[len(arr) // 2]
#     left = []
#     middle = []
#     right = []
#     for x in arr:
#         if x < pivot:
#             left.append(x)
#         elif x > pivot:
#             right.append(x)
#         else:
#             middle.append(x)
#     return quick_sort(left) + middle + quick_sort(right)
# print(quick_sort([5, 2, 9, 1, 7]))


# 5.If there are two classes, then how can you use those class methods in
# another class.---->Multiple inheritance and explain how it works use __mro__()
# class Father:
#     def skills(self):
#         print("Gardening")
# class Mother:
#     def skills(self):
#         print("Cooking")
# class Child(Father, Mother):
#     def show(self):
#         print("Child Skills")
# c = Child()
# c.skills()
# print(Child.__mro__)

# 6.Given a dictonary
# x = {
#     "key1": [1, 2, 3, 5],
#     "key2": [3, 5, 6, 7],
#     "key3": [2, 3, 4, 5, 6, 7]
# }
# A function is_prime(n) that returns True if a number is prime and False otherwise
# check how many prime number are there in values if atleast one print the value.

# def is_prime(n):
#     if n<2:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def find(x):
#     for i in x:
#         for j in x[i]:
#             if is_prime(j)==True:
#                 return {i:j}
# print(find({
#     "key1": [1, 2, 3, 5],
#     "key2": [3, 5, 6, 7],
#     "key3": [2, 3, 4, 5, 6, 7]
# }))

# def find(x):
#     out={}
#     for i in x:
#         if is_prime(x[i])==True:
#             out[i]=x[i]
#     print(out b)
# find(
# x = {
#     "key1": [1, 2, 3, 5],
#     "key2": [3, 5, 6, 7],
#     "key3": [2, 3, 4, 5, 6, 7]
# })

# 7.x = "the string = 17"
# Write a Python program to:
# Extract the numeric value (17) from the string.
# Do not use:
# for or while loops
# Built-in string methods like split(), isdigit()
# Regular expressions (re module)

# x = "the string = 17"
# num = int(''.join(filter(lambda ch: '0' <= ch <= '9', x)))
# print(num)
