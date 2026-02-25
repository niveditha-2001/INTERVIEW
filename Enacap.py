# Encapsulation/Access specifiers: Access specifiers are the members of the class which will specify whether user can access them outside the class or not.
#1.Public
#2.Protected
#3.Private

# i=0
# while(i<5):
#     i=i+1
#     print(i,end="")
#     i+=1

# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def find(a,b):
#     for i in  range(a,b+1):
#         if prime(i)==True:
#             print(i)
# find(2,20)
# def find(start,end):
#     return [num for num in range(start,end+1) if prime(num)]
# print(find(2,30))

# def sam(l,out=[]):
#     for i in l:
#         if i not in out:
#             out+=[i]
#     print(out)
# sam([1,2,3,2,4,5])

# def sam(l):
#     for i in l:
#         if l.count(i)>1:
#             print(l.count(i))
#             l.remove(i)
#     print(l)
# sam([1,2,3,2,4,5])


# using insert
# l=[1,2,4,5]
# l.insert(2,3)
# print(l)
# without using insert
# l = [10, 20, 30, 40]
# index = 2
# value = 50
# l = l[:index] + [value] + l[index:]
# print(l)

# l=[1,2,0,3,4,0,6,7]
# out=[]
# out1=[]
# for i in l:
#     if i!=0:
#         out+=[i]
#     else:
#         out1+=[i]
# print(out+out1)
