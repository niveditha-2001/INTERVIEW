# Remove duplicates but keep order
# Input:  [1,2,3,2,1,4]
# Output: [1,2,3,4]
# def sam(l,out=[]):
#     for i in l:
#         if i not in out:
#             out+=[i]
#     print(out)
# sam([1,2,3,2,1,4])

# # Remove duplicates but keep only last occurrences
# # Input:  [1,2,3,2,1,4,5,4]
# # Output: [3,2,1,5,4]
# l=[1,2,3,2,1,4,5,4]
# out=[]
# for i in reversed(l):   #first occurrences in original order
#     if i not in out:
#         out.append(i)
# print(out[::-1])

# # # ️Remove duplicates but keep the first occurrence
# l=[1,2,3,2,1,4,5,4,6,2,6]
# out=[]
# for i in l:
#     if i not in out:
#         out.append(i)
# print(out)

# # Move all negative numbers to front
# # Input:  [2,-3,5,-1,7]
# # Output: [-3,-1,2,5,7]

# l=[2,-3,5,-1,7]
# l.sort()
# print(l)

# l=[2,-3,5,-1,7]
# res=sorted(l)
# print(res)

# s='apple'
# res=sorted(s)
# print(res)

# d={1:4,4:3,3:1}
# print(dict(sorted(d.items())))

# def sam(l,out=[],out1=[]):
#     for i in l:
#         if i<0:
#             out.append(i)
#         else:
#             out1.append(i)
#     print(out+out1)
# sam([2,-3,5,-1,7])

# # Move zeroes to last position
# l = [1, 2, 0, 3, 4, 0, 6, 7]
# out = kl [i for i in l if i != 0] + [0] * l.count(0)
# print(out) h b

# Rotate list
# Input:  [1,2,3,4,5], k = 2
# Output: [4,5, 1,2,3]

# class Demo:
#     def add(self, a, b, c=0):
#         return a + b + c
# d = Demo()
# print(d.add(10, 20))       # 30
# print(d.add(10, 20, 30))
#
# class demo:
#     def add(self,a,b,c=0):
#         return a+b+c
# d=demo()
# print(d.add())

