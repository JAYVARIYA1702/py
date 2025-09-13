# Inheritance
# Type of inheritance:
# 1. Single Inheritance
# 2. Multi-level Inheritance
# 3. Multiple Inheritance
# 4. Hierarchical Inheritance
# 5. Hybrid Inheritance

# 1. Single Inheritance
# A
# |
# B <-- is a object
# class Parent:
#     def myFirst(self):
#         print("This function is in parent class.")
# class Child(Parent):
#     def mySecond(self):
#         print("This function is in child class.")
        
# obj = Child()
# obj.myFirst()
# obj.mySecond()

# 2. Multi-level Inheritance
# A
# |
# B
# |
# C
# class GrandParent:
#     def myFirst(self):
#         print("This function is in GrandParent class.")
# class Parent(GrandParent):
#     def mySecond(self):
#         print("This function is in Parent class.")
# class Child(Parent):
#     def myThird(self):
#         print("This function is in Child class.")

# obj = Child()
# obj.myFirst()
# obj.mySecond
# obj.myThird()

# 3. Multiple Inheritance
# A   B
#  \ /
#   C
# class Father:
#     def MyFather(self):
#         print("This function is in Father class.")
# class Mother:
#     def MyMother(self):
#         print("This function is in Mother class.")
# class Child(Father, Mother):
#     def MyChild(self):
#         print("This function is in Child class.")

# obj = Child()
# obj.MyFather()
# obj.MyMother()
# obj.MyChild()

# 4. Hierarchical Inheritance
#    A
#   / \
#  B   C
# class Parent:
#     def Myfunction(self):
#         print("This function is in Parent class.")
# class Child1(Parent):
#     def Myfunction1(self):
#         print("This function is in Child1 class.")
# class Child2(Parent):
#     def myFunction2(seld):
#         print("This function is in Child2 class.")
        
# obj1 = Child1()
# obj1.Myfunction()
# obj1.Myfunction1()
# obj2 = Child2()
# obj2.Myfunction()
# obj2.myFunction2()

#5. Hybrid Inheritance
#    A
#   / \
#  B   C
#   \ /
#    D        
class GrandParent():
    def MyFunction(self):
        print("This Function is in grandparent calss")
class Parent1(GrandParent):
    def MyFunction1(self):
        print("This Function is in Parent1 calss")
class Parent2(GrandParent):
    def MyFunction2(self):
        print("This Function is in Parent2 calss")
class Child(Parent1, Parent2):
    def MyFunction3(self):
        print("This Function is in Child calss")
        
obj = Child()
obj.MyFunction()
obj.MyFunction1()
obj.MyFunction2()
obj.MyFunction3()