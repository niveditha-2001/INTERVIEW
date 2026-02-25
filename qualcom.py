# s="who are you"
# res=s.replace(" ","")
# print(res)

# s="who are you"
# l=s.split()
# res=''.join(l)
# print(res)

# l=[3,45,62,32,7]
# l.sort()
# print(l)

# s='apple'
# # l=(3,56,4,2,7)
# res=sorted(s) #but it will gave output in the form of list
# print(res)

# d={'banana':5,'apple':10,'orange':8}
# res=dict(sorted(d.items()))
# print(res)

# d={'banana':5,'apple':10,'orange':8}
# res=dict(sorted(d.items()))
# print(res)

# s="####Hello world####"
# res=s.replace(' ','')
# print(s.strip('#'))

# lambda is a keyword or function which is used to perform small operations in python.
# var=lambda args : expression
# var=lambda args : TSB if <cond> else FSB
# var = lambda x:True if x%2==0 else False
# print(var(6))

# # Remove the elements divisible by 2 in a list
# l=eval(input('enter the list'))
# out=[]
# for i in l:
#     if i%2!=0:
#         out.append(i)
# print(out)

# #class is a blueprint which as properties or functionalities and states or behaviour of an object.
# class car:
#     def __init__(self,brand,color):
#         self.brand=brand
#         self.color=color
#     def start(self):
#         print(f'{self.brand} car is starting...')
#     def display(self):
#         print(f'Brand:{self.brand},Color:{self.color}')
# car1=car("Tesla","red")
# car2=car("BMW","Black")
# car1.start()
# car2.display()

# a=[1,2]
# b=[1,2]
# print(a==b)
# print(a is b)

# for mutuble only memory allocation is different that time a is b is false

# It is an inheritance process in which the properties of parent class will get derived to child class by considering more than one level.

# with open('app.log','w') as var:
#     var.writelines(['banana\n',"grapes"])
#     print(var)

# s="banana"
# with open("app.log",'r') as v:
#     res=v.read()
#     if s in res:
#         print("True")
#     else:
#         print("False")

# s='deserts'
# with open('app.log','r') as var:
#     res=var.read()
#     if s in res:
#         print("True")
#     else:
#         print("False")


# import csv
# data=[
#     ['Name','Age','City'],
#     ['Alice',23,'Delhi'],
#     ['Bob',24,'Hyderabad'],
#     ['Charlie',25,'Chennai']
# ]
# with open("people.csv",'w',newline='') as var:
#     res=csv.writer(var)
#     res.writerows(data)
#     print("Data is added successfully to people file")
# with open('people.csv','r') as v:
#     res=csv.reader(v)
#     for i in res:
#         print(i)

# import json
# data = {
#     "orange": 1,
#     "banana": 2,
#     "guava": 3
# }
# with open("data.json", "w") as v:
#     json.dump(data, v)
# with open("data.json", "r") as f:
#     data = json.load(f)
#     print(data)

# # l=[1,2[3,4]]
# def flat(l):
#     out=[]
#     for i in l:
#         if type(i)!=list:
#             out.append(i)
#         else:
#             # flat(i)
#             out.extend(flat(i))
#     return out
# print(flat( [1, 2, [3, 4, 5], 6, [7, 8, 9]]))
# print(flat([1,2,[3,4]]))

# def add(a,b):
#     return a+b
# def test_add():
#     assert add(2,3)==5
#     assert add(1,-1)==0
#     return "All test cases are passed"
# print(test_add())

# import os
# print(os.getcwd())
# print(os.listdir())
# os.mkdir('test2_folder')

# import sys
# print(sys.version)
# print(sys.argv)
# sys.exit()

# Pytest
# def add(a, b):
#     return a + b
# def substract(a, b):
#     return a - b

# import pytest
# from calculator import add,substract
# class TestCalculator:
#     def test_add(self):
#         assert add(2,3)==5
#         assert add(1,-1)==0
#         assert add(5,6)==11
#     def test_substract(self):
#         assert substract(9,4)==5
#         assert substract(10,6)==4
#         assert substract(7,6)==1
# if __name__=="__main__":
#     pytest.main()


# import unittest
# from calculator import add,substract
# class TestCalculator(unittest.TestCase):
#     def test_add(self):
#         self.assertEqual(add(2,3),5)
#         self.assertEqual(add(5,6),11)
#         self.assertEqual(add(3,3),6)
#     def test_substract(self):
#         self.assertEqual(substract(1,-1),0)
#         self.assertEqual(substract(6,2),4)
#         self.assertEqual(substract(4,3),1)
# if __name__=="__main__":
#     unittest.main()


# import re
# s="apple123#$"
# # res=re.findall(r'[^A-Z a-z 0-9]+',s)
# res=re.findall(r'\d+',s)
# print(res)


# import re
# names=['Kiran','Asha','vivek','Anil','Kavya','ravi']
# for name in names:
#     if re.match(r'^[KA]',name):
#         print(name)


# import re
# names=['Kiran','Alice','Kavya','Arya','Niveditha']
# for i in names:
#     if re.match(r'^[KA]',i):
#         print(i)

# import re
# text="who are you"
# res=re.sub("\s+", "", text)
# print(res)
# import re
# text="who are you"
# res=re.sub("\s+","",text)
# print(res)

# import re
# pattern = r"^[6-9][0-9]{9}$"
# number = "9876543210"
# if re.match(pattern, number):
#     print("Valid phone number")
# else:
#     print("Invalid phone number")

# import re
# pattern= r'^[a-z]{13}\d{3}@gmail\.com'
# s='nivedithanivi992@gmail.com'
# if re.match(pattern,s):
#     print("valid")
# else:
#     print("invalid")

# import re
# names=['Kiran','Asha','vivek','Anil','Kavya','ravi']
# for name in names:
#     if re.match(r'^[KA]' ,name):
#         print(name)

# import threading
# import time
# def print_numbers():
#     for i in range(1,6):
#         print(f'Number:{i}')
#         time.sleep(1)
# def print_letters():
#     for letter in ['A','B','C','D','E']:
#         print(f"Letter:{letter}")
#         time.sleep(1)
# t1=threading.Thread(target=print_numbers)
# t2=threading.Thread(target=print_letters)
# t1.start()   #start the thread
# t2.start()
# t1.join()    #It makes the main program to wait until the thread finishes.
# t2.join()
# print("done!")


# with open("app1.log", "w") as f:
#     f.write("INFO: Application started\n")
#     f.write("INFO: Connecting to database\n")
#     f.write("ERROR: Database connection failed\n")
#     f.write("WARNING: Low memory\n")
#     f.write("Error: Invalid user input\n")
#     f.write("INFO: Application stopped\n")
# error_count=0
# with open("app1.log", "r") as log, open("error.log", "w") as err:
#     for line in log:
#         if "error" in line.lower():
#             err.write(line)
#             error_count+=1
# print("Total error lines",error_count)

# # using count for count we need to read once again
# with open("app1.log", "r") as log:
#     content = log.read().lower()
#     error_count = content.count("error")
# print("Total error lines:", error_count)

# import pytest
# def divide(a, b):
#     return a / b
# def test_divide_by_zero():
#     with pytest.raises(ZeroDivisionError):
#         divide(10, 0)

# import pytest
# @pytest.fixture
# def sample_data():
#     return [1, 2, 3, 4]
# def test_length(sample_data):
#     assert len(sample_data) == 4

# import pytest
# @pytest.mark.parametrize("a,b,expected", [
#     (1, 2, 3),
#     (3, 4, 7),
#     (10, 20, 30)
# ])
# def test_add(a, b, expected):
#     assert a + b == expected

