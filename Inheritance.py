# # Single level inheritance
# It is an inheritance process in which the properties of parent class will get derived into child class by considering only one level
# #Real time: A car is a type of vehical
# Parent class
# class Parent:
#     def display_parent(self):
#         print("This is the parent class")
# # Child class
# class Child(Parent):
#     def display_child(self):
#         print("This is the child class")
# # Object
# obj = Child()
# obj.display_parent()
# obj.display_child()

#Multilevel inheritance
#Real Time: Electric car-->car-->vehical
# class Grandparent:
#     def grandparent_info(self):
#         print("Grandparent: Wise")
# class Parent(Grandparent):
#     def parent_info(self):
#         print("Parent: Responsible")
# class Child(Parent):
#     def child_info(self):
#         print("Child: Energetic")
# obj = Child()
# obj.grandparent_info()
# obj.parent_info()
# obj.child_info()

# #Multiple inheritance
# # Real time: A smart car has both GPS and music player features.
# class Father:
#     def father_info(self):
#         print("Father: Hardworking")
# class Mother:
#     def mother_info(self):
#         print("Mother: Caring")
# class Child(Father, Mother):
#     def child_info(self):
#         print("Child: Smart")
# obj = Child()
# obj.father_info()
# obj.mother_info()
# obj.child_info()

##Heirarchical inheritance
## Bank account(parent class) {savings account, fixeddeposit account, current account}(child class)
# class Parent:
#     def parent_info(self):
#         print("Parent class")
# class Child1(Parent):
#     def child1_info(self):
#         print("This is Child 1")
# class Child2(Parent):
#     def child2_info(self):
#         print("This is Child 2")
# obj1 = Child1()
# obj2 = Child2()
# obj1.parent_info()
# obj1.child1_info()
# obj2.parent_info()
# obj2.child2_info()

# #Hybrid inheritance
## Company → Manager → TeamLead
# class Grandparent:
#     def grandparentinfo(self):
#         print("Grandparent class")
# class Father(Grandparent):
#     def father(self):
#         print("Father claass")
# class Mother(Grandparent):
#     def mother(self):
#         print('Mother class')
# class Child(Father,Mother):
#     def child(self):
#         print("child class")
# obj=Child()
# obj.grandparentinfo()
# obj.father()
# obj.mother()
# obj.child()

# class Parent:
#     def display(self):
#         print("This is the Parent class")
#
# class Child(Parent):
#     def display(self):
#         super().display()
#         print("This is the child class")
# obj=Child()
# obj.display()

#super():super() is used in inheritance to call a method from the parent (super) class.
# It helps avoid repeating code and supports multiple inheritance safely.
# class parent:
#     def display1(self):
#         print("This is the parent class")
# class child(parent):
#     def display2(self):
#         super().display1()
#         print("This is the child class")
# obj=child()
# obj.display1()
# obj.display2()

# # using super() and __init__ method
# class parent:
#     def __init__(self, name):
#         self.name=name
# class child(parent):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age
# obj=child("Niveditha",24)
# print(obj.name,obj.age)

# class parent:
#     def __init__(self,name):
#         self.name=name
# class child(parent):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age
# obj=child("Yathish",28)
# print(obj.name,obj.age)



