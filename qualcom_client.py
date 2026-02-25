# # # Pyramid
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i) + "*"*(2*i-1) )

# # convert integer to binary
# n=10
# binary=bin(n)
# print(binary)  #0b1010 , 0b is binary literal

# # without using inbuilt
# n = 10
# res= ""
# while n > 0:
#     res = str(n % 2) + res
#     n //= 2
# print(res)

# # convert binary to integer
# binary = "1010"
# num = int(binary, 2)
# print(num)

# #without using inbuilt
# binary = "1100"
# res= 0
# for i in binary:
#     res= res * 2 + int(i)
# print(res)

# cyclic import:
# import file1 to import file2 ,
# and import file2 to import file1

# # In a given list find even and odd and add "Zero" after the odd number
# l=[1,2,3,4,5]
# for i in range(0,len(l)+1):
#     if l[i]%2==1:
#         l.insert(i+1,0)
#         for j in l:
#             if j%2==0:
#                 print(j,'even')
#             else:
#                 print(j,"odd")

# l=[1,2,3,4,5]
# out=[]
# for i in l:
#     if i%2==0:
#         out+=[i,"even"]
#     else:
#         out+=[i,"odd"]
#         out+=[int("0")]
# print(out)

# Remove duplicates but keep only last occurrences
# Input:  [1,2,3,2,1,4,5,4]
# Output: [3,2,1,5,4]
# l=[1,2,3,2,1,4,5,4]
# out=[]
# for i in reversed(l):   #first occurrences in original order
#     if i not in out:
#         out.append(i)
# print(out[::-1])

# # ️Remove duplicates but keep the first occurrence
# l=[1,2,3,2,1,4,5,4,6,2,6]
# out=[]
# for i in l:
#     if i not in out:
#         out.append(i)
# print(out)

# # Find elements that appear only once
# l = [1, 2, 3, 1, 2, 4]
# out = []
# for i in l:
#     if l.count(i) == 1:
#         out.append(i)
# print(out)

# a = [1,2,3,4]
# b = [3,4,5,6]
# out=[]
# for i in a:
#     if i in b:
#         out+=[i]
# print(out)

# # Find missing number
# l=[1,2,3,4,6,7,8,9,10]
# for i in range(1,len(l)):
#     if i not in l:
#         print(i)

# # Insert element at the end
# l = [1, 2, 3]
# l.insert(len(l), 99)
# print(l)

# # Swap keys and values
# d={'a':1,'b':2,'c':3,'d':4}
# out={}
# for i,j in d.items():
#     # print(j,i)
#     out[j]=i
# print(out)

# # Insert new key-value only if key doesn't exist
# d1={'a':1,'b':2,'c':3}
# if "d" not in d1:
#     d1["d"]=4
# print(d1)

# # Find key with maximum value
# d = {"a": 10, "b": 50, "c": 20}
# print(max(d, key=d.get))

# Removing whitespaces from strings
# s = ['  hello  ', '  world ', ' python  ']
# res = map(str.strip, s)
# print(list(res))

# # When you pass None as the function:
# # Python automatically removes falsy values.
# words = ["apple", "", "banana", "", "cherry"]
# non_empty = filter(None, words)
# print(list(non_empty))

# s = "hello geeks"
# s1 = "H" + s[1:]                   # update first character
# s2 = s.replace("geeks", "GeeksforGeeks")  # replace word
# print(s1)
# print(s2)

# # Python3 program to show the
# text = 'geeKs For geEkS'
# print("\nConverted String:")
# print(text.upper())
# print("\nConverted String:")
# print(text.lower())

# #first letter of every word in a string should be capital
# print("\nConverted String:")
# print(text.title())

# print("\nConverted String:")
# print(text.swapcase())

# # First letter in the string should be capital
# print("\nConverted String:")
# print(text.capitalize())

# print("\nOriginal String")
# print(text)

# a = []
# a.append([1, [2, 3], 4])
# print(a)
# a.extend([7, 8, 9])
# print(a)
# print(a[0][1][1] + a[2])

# a = [x for x in (x for x in 'Geeks 22966 for Geeks' if x.isdigit())
# if (x in ([x for x in range(20)]))]
# print(a)

# a = 'Geeks 22536 for 445 Geeks'
# b = [x for x in (int(x) for x in a if x.isdigit()) if x%2 == 0]
# print(b)

# li = [2, 3, 9]
# li = [[x for x in[li]] for x in range(3)]
# print (li)

# # statement 1
# li = range(100, 110)
# statement 2
# print (li.index(105))

# def gfg(x,li=[]):
# 	for i in range(x):
# 		li.append(i*i)
# 	print(li)

# a = ['Learn', 'Quiz', 'Practice', 'Contribute']
# b = a
# c = a[:]
#
# b[0] = 'Code'  ['Code', 'Mcq', 'Practice', 'Contribute']
# c[1] = 'Mcq'   ['Code', 'Mcq', 'Practice', 'Contribute']
#
# count = 0
# for c in (a, b, c):
# 	if c[0] == 'Code':
# 		count += 1
# 	if c[1] == 'Mcq':
# 		count += 10
# print (count)

# d = {1 : {'A' : {1 : "A"}, 2 : "B"}, 3 :"C", 'B' : "D", "D": 'E'}
# print(d[d[d[1][2]]], end = " ")
# print(d[d[1][2]])

# n = int(input("Enter number of terms: "))
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b
