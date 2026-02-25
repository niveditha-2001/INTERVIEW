#Polymorphism: Implementing same thing in different ways.
#Real time: numbers and string --> +operator works differently

# #1.Method overloading (not happen in python so, method overriding is takes place)
# Python does not support traditional method overloading, but we can achieve similar
# behavior using default arguments or *args.
# Same method name, different number of arguments
# class Math:
#     def add(self, a, b=0, c=0):
#         return a + b + c
# obj = Math()
# print(obj.add(2))
# print(obj.add(2, 3))
# print(obj.add(2, 3, 4))

# # Using *args Example
# def add(*args):
#     total = 0
#     for i in args:
#         total += i
#     return total
# print(add(2, 3))        # 5
# print(add(1, 2, 3, 4))  # 10
# print(add())            # 0

# # 2.Method overriding:If we are using same method name to perform different
# operations the address of old method will get override by the address of new method.
# Child class provides its own implementation of a method that already exists in the parent class.
# Method overriding means redefining a parent class method in the child class
# so that, at runtime, the child class method’s reference is
# used instead of the parent’s for that object.

# class Animal:
#     def sound(self):
#         print("Animal makes a sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# class Cat(Animal):
#     def sound(self):
#         print("Cat meow")
# a=Animal()
# b=Dog()
# c=Cat()
# a.sound()
# b.sound()
# c.sound()

# Method Resolution Order (MRO):
# Python first checks Dog class
# Finds sound() in Dog
# Calls Dog’s method (address B)
# Parent method (address A) is ignored for this object
# ✔️ This is where your “address override” idea applies — but only at runtime and per object

# Compile time is the phase when source code is translated into
# machine code (or bytecode) and checked for errors before the program runs.
# Runtime is the phase when the program is actually executing, line by line.

# #3.Operator overloading
#It is a phenomenon of using same operator to perform two or more different operations.
# # '+' works for both numbers and strings
# print(10 + 20)        # Addition
# print("Hello " + "World")  # Concatenation

# # 4. Function Polymorphism
# # Same function works with different data types.
# print(len("Python"))
# print(len([1, 2, 3, 4]))
# print(len({1: "a", 2: "b"}))

# 5. Duck Typing(behaviour based polymorphism)
# Object’s behavior matters, not its class.
# “If it looks like a duck and quacks like a duck, it is a duck."
# class Bird:
#     def fly(self):
#         print("Bird can fly")
#
# class Airplane:
#     def fly(self):
#         print("Airplane can fly")
#
# def make_fly(obj):
#     obj.fly()
# b = Bird()
# a = Airplane()
# make_fly(b)
# make_fly(a)

# No inheritance required, only method presence
# Bird has a fly() method
# Airplane has a fly() method
# ❌ No inheritance
# ❌ No common parent class
# ✔ Only same method name matters
# def make_fly(obj):
#     obj.fly()
# make_fly() does not care about object type
# It only calls obj.fly()
# What happens internally?
# Python does not check class name
# Python does not check inheritance
# Python only checks:
# ❓ “Does this object have a fly() method?”
# ✔ Yes → method is called
# ✔ Different behavior → runtime polymorphism