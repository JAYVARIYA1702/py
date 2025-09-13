# OOPS
# code structure-groupuing
# code reusability

#class object
# class Demo:
#     a = 10 #data-member
#     def test(): # function-member
#         # print("test function", day)
#         print("test function")
        

# # day = 1085  global variable
# print(Demo.a)
# Demo.test()

# ---------------------
# Constructor
# function name same as class name that called constructor
# automatically call

class Demo():
    a = 10
    def __init__(self, abc=0):
        print("this is constructor")
        print("a =",self.a)
        print("abc =",abc)                
a = Demo()