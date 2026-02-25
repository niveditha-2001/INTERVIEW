# # Find prime numbers in a list
# l=[1,2,3,4,5,6]
# def prime(n):
#     if n<=1:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def sam(l,out=[]):
#     for j in l:
#         if prime(j)==True:
#             out+=[j]
#     return out
# print(sam([3,4,5,6]))

# # Remove duplicates from list without using set
# l=[1,2,3,1,2,4,5]
# print(list(set(l)))
# def sam(l,out=[]):
#     for i in l:
#         if i not in out:
#             out.append(i)
#     print(out)
# sam([1,2,3,1,2,4,5])

# # Count frequency of each element
# # l=[1,2,2,3,3,3]
# def sam(l,out={}):
#     for i in l:
#         out[i]=l.count(i)
#     print(out)
# sam([1,2,2,3,3,3])

# def fibonacci(n):
#     a,b=0,1sxza
#     for i in range(n):
#         print(a,end=" ")
#         a,b=b,a+b
# fibonacci(9)

# # a,b=[1,2,3], [2,3,4]
# def sam(a,b):
#     for i in a:
#         if i in b:
#             print(i)
# sam([1,2,3], [2,3,4])

# # s="I love Python"
# def sam(s):
#     rev=''
#     for i in s:
#         rev=i+rev
#     print(rev)
# sam("I love Python")

# # find the missing number in a list
# # l=[1,2,3,5]
# def missing(l):
#     n = len(l) + 1
#     # out=[]
#     for i in range(1, n + 1):
#         if i not in l:
#             return i
# print(missing([1, 2, 3, 5]))

# l = [1,2,4,7]
# out = []
# for i in range(l[0],l[-1]):
#        if i not in l:
#            out+=[i]
# print(out)

# read content and reverse
# with open("file.txt", "r") as f:[
#     data = f.read()
#     print(data[::-1])
# rev = data[::-1]
# print(rev)
# with open("output.txt", "w") as f:
#     f.write(rev)
# print("Data reversed successfully!")


