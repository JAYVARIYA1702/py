    # neon number

# import math

# num = int(input("Enter a number: "))
# sq = int(math.pow(num, 2))
# sum = 0

# while sq > 0:
#     sum += sq % 10
#     sq = math.floor(sq / 10)   

# if sum == num:
#     print(num, "is a Neon Number")
# else:
#     print(num, "is Not a Neon Number")
    
    # armstrong number

# import math

# num = int(input("Enter a number: "))
# sq = int(math.pow(num, 2))
# sum = 0

# for digit in str(sq):   
#     sum += int(digit)

# if sum == num:
#     print(num, "is a Neon Number")
# else:
#     print(num, "is Not a Neon Number")

    # perfect number
    
# import math
# num = int(input("Enter a number: "))
# sum = 0
# for i in range(1, num):
#     if(num % i == 0):
#         sum += i
# if sum == num:
#     print(num, "is a Perfect Number")
# else:
#     print(num, "is Not a Perfect Number")
    
    #spy number
    
# import math
# num = input("Enter a number: ")
# sum = 0
# prod = 1
# for digit in str(num):
#     d = int(digit)
#     sum += d
#     prod *= d
# if sum == prod :
#     print(num, "is a Spy Number")   
# else:
#     print(num, "is Not a Spy Number")

    # palindrome number
import math
num = input("Enter a number: ")
rev = ""
for d in num:
    rev = d + rev
if num == rev:
    print(num, "is a Palindrome Number")
else:
    print(num, "is Not a Palindrome Number")