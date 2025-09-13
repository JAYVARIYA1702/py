# a = 12
# b = 13
a = int(input("Enter a number: "))
b = int(input("Enter b number: "))
c = int(input("Enter a choice: "))

match (c):
    case 1:
        total=a+b
        print(total)
    case 2:
        multi=a*b
        print(multi)
    case 3:
        substraction=a-b
        print(substraction)
    case 4:
        division=a/b
        print(division)
    case 5:
        modulo=a%b
        print(modulo)
    case _:
        print("=====")  