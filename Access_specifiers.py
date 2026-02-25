class Student:
    def __init__(self, name, age):
        self.name = name    # public
        self.age = age      # public

s = Student("Rahul", 20)
print(s.name)
print(s.age)

class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
s=student('yathish G P',28)
print(s.name)
print(s.age)


class student:
    def __init__(self,name,age):
        self._age=age
class child(student):
    def show_age(self):
        print(self._age)
c=child('anusha',25)
c.show_age()



# class Bank:
#     def __init__(self):
#         self.__balance = 1000   # private
#
#     def show_balance(self):
#         print(self.__balance)
#
# b = Bank()
# b.show_balance()

