# def linear_search(l,key):
#     for i in range(0,len(l)):
#         if l[i]==key:
#             return i
#     return 'element not found'
# print(linear_search([30,60,3,88,7,9],7))

def binary_search(l,value):
    l.sort()
    li=0
    hi=len(l)-1
    while li<=hi:
        mid=(li+hi)//2
        if l[mid]==value:
            return mid
        elif value>l[mid]:
            li=mid+1
        else:
            hi=mid-1
    return -1

def binary_search(l,value):
    l.sort()
    li=0
    hi=len(l)-1
    while li<=hi:
        mid=(li+hi)//2
        if l[mid]==value:
            return mid
        elif value>l[mid]:
            li=mid+1
        else:
            hi=mid-1
    return -1
# def binary_search(l, value):
#     l.sort()
#     li = 0
#     hi = len(l) - 1
#     while li <= hi:
#         mid = (li + hi) // 2
#         if l[mid] == value:
#             return mid
#         elif value > l[mid]:
#             li = mid + 1
#         else:
#             hi = mid - 1
#     return -1  # value not found
# print(binary_search([10,46,60,70,65,80],70))
# print(binary_search([10,46,60,65,80],46))
# print(binary_search([1,5,6,7,8,9],9))
# print(binary_search([1,5,6,7,8,9],10))
