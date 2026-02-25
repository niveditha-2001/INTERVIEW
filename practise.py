# s='chritmas'
# i=int(input('enter the index number'))
# print(s[:i:]+s[i+1::])

# s='sunday'
# print(s[-1]+s[1:len(s)-1:]+s[0])

# s=input('enter the string')
# s1='hello'
# if s[:5:]==s1:
#     print(s)
# else:
#     print(s1+s)

# s='code'
# res=''
# out=''
# for i in s:
#     res+=i
#     out+=res
# print(out)

# l=eval(input('enter the list'))
# n=int(input("enter the num"))
# for i in range(0,4):
#     if n==l[i]:
#         print("True")
#         break
# else:
#     print("False")

# l=eval(input('enter the list'))
# s=0

# for i in l:
#     if i==10:
#         break
#     else:
#         s+=i
# print(s)

# l=eval(input('enter the list'))
# for i in range(0,len(l)):
#     if l[i]==1 and l[i+1]==2 and l[i+2]==3:
#         print("True")
#         break
# else:
#     print("False")

#Most frequent element in a list
# l=[1,2,3,4,5,1,2,7]
# def sam(l):
#     c=l.count(l[0])
#     v=l[0]
#     for i in range(1,len(l)):
#         if l.count(l[i])>c:
#             c=l.count(l[i])
#             v=l[i]
#     print(v)
# sam([2,1,2,3,1,2,4,5,6])


# var = 10
# for i in range(10):
#     for j in range(2,10,1):
#         if var % 2 == 0:
#             continue
#         else:
#             var += 1
# print(var)

# def gcd(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a
# def lcm_and_gcd(a, b):
#     g = gcd(a, b)
#     l = abs(a * b) // g
#     return [l, g]
# print(lcm_and_gcd(5,10))

# l=[10,40,30,90,100,76,150]
# n=int(input('enter the largest number which you want'))
# out=[]
# for i in range(n):
#     max_val=float('-inf')
#     for j in l:
#         if j not in out and j>max_val:
#             max_val=j
#     out.append(max_val)
# if n<=len(l):
#     print(f'{n} largest number',out[-1])
# else:
#     print('invalid')
