# increase number
# a = int(input("Enter A = "))
# i=1

# while i<=a:
#     print(i)
#     i+=1

# decrease number
    
# a = int(input("Enter A: "))
# i = a  # start from the input number

# while i >= 1:
#     print(i)
#     i -= 1  # decrement i
    
    
# prime number

# n = int(input("Enter number: "))
# i = 2

# while i < n:
#     if n % i == 0:
#         print("Not Prime")
#         break
#     i += 1
# else:
#     print("Prime")

# spy number

# n = int(input("Enter number: "))
# sum = 0
# prod = 1
# temp = n

# while temp > 0:
#     num = temp % 10
#     sum += num
#     prod *= num
#     temp //= 10

# if sum == prod:
#     print("Spy Number")
# else:
#     print("Not a Spy Number")
    


    # factorial number

# num = int(input("Enter a number: "))
# fact = 1
# i = 1

# while i <= num:
#     fact *= i
#     i += 1

# print("Factorial:", fact)

    # palidrom number
    
# num = int(input("Enter a number: "))
# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num //= 10

# if original == reverse:
#     print("Palindrome Number")
# else:
#     print("Not a Palindrome")

#armstrong number
# num = int(input("Enter a number: "))
# num = int(input("Enter a number: "))
# temp = num
# sum = 0
# while temp > 0:
#     digit = temp % 10
#     sum += digit ** 3
#     temp //= 10
# if sum == num:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")

# fibonacci series
n = int(input("Enter the number of terms: "))
a, b = 0, 1
count = 0
while count < n:
    print(a, end=' ')
    a, b = b, a + b
    count += 1
          