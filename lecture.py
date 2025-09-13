# for loop

# for(start ; main ; ++ , --)
# range
# start not add => 0
# <= -->  not
# >= --> not

#  <
#  >
# ++ => auto
# -- => process write


# for i in range(1,11):
#     print(i)

# for i in range(10,0,-1):
#     print(i)


#     1
#    12
#   123
#  1234
# 12345
# 1 to 5
# 1 to var

# for i in range(1,6):
#     for k in range(5,i,-1):
#         print(" ",end="")
#     for j in range(1 , i+1):
#         print(j,end="")
#     print()


# no argu, no return
def myFunction():
    print("=====test======")
myFunction()

# with argu , no return

# def myData(a,b):
#     total=a+b
#     print(total)
# myData(12,23)

# no argu , with return

# def myFun():
#     return 5*5

# st = myFun()
# print(st)

# with argu , with return

# def myFunction(a):
#     return a*a
# st = myFunction(12)
# print(st)


# optional parameter


def myFun(a=78,b=0):
    total=a+b
    print(total)
myFun() # 78
myFun(12) # 12