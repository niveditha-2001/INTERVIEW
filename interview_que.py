# # 1.Factorial
# n=int(input('enter the number'))
# res=1
# for i in range(1,n+1):
#     res*=i
# print(res)

# # using recursion
# def fact(n):
#     if n==1:
#         return 1
#     return n*fact(n-1)
# print(fact(4))

# n=int(input('enter the number'))
# i=1
# res=1
# while i<=n:
#     res*=i
#     i+=1
# print(res)

# # 2.sum of n natural numbers
# n=int(input('enter the number'))
# i=0
# res=0
# while i<=n:
#     res+=i
#     i+=1
# print(res)

# # 3.Reverse string
# s=input('enter the string')
# # print(s[::-1])
# rev=''
# for i in s:
#     rev=i+rev
# print(rev)

# # # 4.Reverse the number
# n=12345
# res=0
# while n>0:
#     ld=n%10
#     res=res*10+ld
#     n=n//10
# print(res)

# # 5.Adding the numbers
# n=12345
# res=0
# while n>0:
#     ld=n%10
#     res=res+ld
#     n=n//10
# print(res)

# # 6.Palindrome
# s=input("enter the string")
# if s==s[::-1]:
#     print("palindrome")
# else:
#     print("not")

# # 7.Armstrong
# n=int(input('enter the number'))
# digit=len(str(n))
# res=0
# for i in str(n):
#     res+=int(i)**digit
# if res==n:
#     print("Armstrong")
# else:
#     print("not armstrong")


# #8. Get the values which are not present in the list
# l = [-2, 0, 5, 12]
# out = []
# for i in range(l[0],l[-1]):
#        if i not in l:
#            out+=[i]
# print(out)

# # 9.Perfect number
# n=int(input('enter the number'))
# res=0
# for i in range(1,n):
#     if n%i==0:
#         res+=i
# if res==n:
#     print("perfect number")
# else:
#     print("not perfect")

# # 10. Prime number
# n=int(input('enter the number'))
# for i in range(2,n):
#     if n%i==0:
#         print('not prime')
#         break
# else:
#     print('prime')

# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# print(prime(4))
# 11.sort(),it is an list method and sorted,it is an inbuilt function we can apply this for l,t,string but output will be in list difference
# l=[1,60,10,49,58]
# l.sort()
# print(l)

# s='apple'
# # l=[45,34,78,23,90]
# # t=('apple','orange','banana')
# res=sorted(s)
# print(res)


#join(): It is an inbuilt function, which is used to join the splited collection in the form of string
# syntax: separator.join(iterable)
# l=['python', 'is', 'easy']
# # s='python is too easy'
# # t=('appa','amma','is','my','favourite')
# res=' '.join(l)
# print(res)

# nums = [1, 2, 3,'appa']
# t=('appa','I','love','you')
# # res=' '.join(t)
# # print(res)
# # '-'.join(nums)   # ❌ TypeError (not strings)
# res='-'.join(map(str, nums))  # ✅ '1-2-3'
# print(res)


# #check whether the give list is homogeneous or heterogeneous
# def is_homo(l):
#     for i in l:
#         if type(l[0])!=type(i):
#             return 'heterogenous'
#     return 'homogeneous'
# print(is_homo([23,45,6,7,9]))
# print(is_homo([23,45,6,7,'lofer',9.0]))

# def sam(l):
#     for i in l:
#         if type(l[0])!=type(i):
#             return 'hetegeneous'
#     return 'homogeneous'
# print(sam([23,45,6,7,9]))

# def fib(n):
#     a=0
#     b=1
#     if n<0:
#         print("invalid")
#     elif n==0:
#         return 0
#     else:
#         for i in range(0,n):
#             print(a,end=" ")
#             c=a+b
#             a=b
#             b=c
# fib(10)
# #WAF to store factorial of all the numbers between the range from 2 to 10 only if the number is prime.
# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def fact(n):
#     res=1
#     for j in range(1,n+1):
#         res*=j
#     return res
# def find(a,b):
#     out=[]
#     for k in range(a,b+1):
#         if prime(k)==True:
#             out.append(fact(k))
#     print(out)
# find(2,10)

# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def fact(n):
#     res=1
#     for i in range(1,n+1):
#         res*=i
#     return res
# def find(a,b):
#     out=[]
#     for i in range(a,b+1):
#         if prime(i)==True:
#             out+=[fact(i)]
#     print(out)
# find(2,10)

# # 7.Strong number : 145=1!+4!+5! The sum of factorial of the number
# def fact(n):
#     res=1
#     for i in range(1,n+1):
#         res*=i
#     return res
# def sum(n):
#     s=0
#     for i in str(n):
#         s+=fact(int(i))
#     return s==n
# def find(a,b):
#     for i in range(a,b+1):
#         if sum(i)==True:
#             print(i)
# find(1,1000)

# #Leap year
# year=int(input('enter the year'))
# if year%100==0:
#     if year%400==0:
#         print("leap year")
#     else:
#         print("not leap year")
# else:
#     if year%4==0:
#         print("leap year")
#     else:
#         print("not leap year")

# # Largest number in a list
# l1 = [100, 21, 3, 46,46, 5]
# l=list(set(l1))
# n = int(input("Enter the largest element you want:"))
# out = []
# for i in range(n):
#     max_val = float('-inf')
#     for j in l:
#         if j not in out and j > max_val:
#             max_val = j
#     out.append(max_val)
#
# if n <= len(l):
#     print(f"{n} Largest no:",out[-1])
# else:
#     print("Invalid")


# # Smallest number in a list
# l1=[4,32,23,56,90,10]
# l=set(list(l1))
# n=int(input('enter the smallest number you want'))
# out=[]
# for i in range(n):
#     max_val=float("inf")
#     for j in l:
#         if j not in out and j<max_val:
#             max_val=j
#     out.append(max_val)
# if n<=len(l):
#     print(f"{n} largest no.",out[-1])
# else:
#     print("invalid")


# Flatten a nested list
#  [1, [2, [3, 4]], 5] → [1, 2, 3, 4, 5]

# def flat(l,out=[]):
#     for i in l:
#         if type(i)!=list:
#             out.append(i)
#         else:
#             flat(i)
#     return out
# print(flat([1, [2, [3,[7,8] ,4]], 5]))

# Check if string is palindrome ignoring spaces and case
# s=input('enter the string')
# s='Malaya lam'
# l=s.split()
# res=''.join(l)
# print(res)
# s1=res.upper()
# print(s1)
# if s1==s1[::-1]:
#     print('palindrome')
# else:
#     print("not palindrome")


# class Parent:
#     def display(self):
#         print("This is the Parent class")
#
# class Child(Parent):
#     def display(self):
#         super().display()     # calling Parent class method
#         print("This is the Child class")
#
# obj = Child()
# obj.display()

# class Parent:
#     def __init__(self, name):
#         self.name = name
# class Child(Parent):
#     def __init__(self, name, age):
#         super().__init__(name)   # calling Parent __init__
#         self.age = age
# obj = Child("Niveditha", 22)
# print(obj.name, obj.age)

# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2*i - 1))
