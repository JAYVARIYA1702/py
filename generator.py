# generator

# 1.palidrom number between 10 to 1000

# print("palidrom number between 10 to 1000")

# def myFunction(i):
#     while(i<=1000):
#         n = i
#         sum = 0
#         while(n>0):
#             rem = n%10
#             sum = sum*10 + rem 
#             n = n//10
#         if(i==sum):
#             yield i
#         i += 1
# for j in myFunction(10):
#     print(j)


# 2.spy number between 10 to 1000
# print("\n")
# print("spy number between 10 to 1000")
# print("\n")
# def myFunction(i):
#     while(i<=1000):
#         n = i
#         sum = 0
#         mul = 1
#         while(n>0):
#             rem = n%10
#             sum = sum + rem 
#             mul = mul * rem
#             n = n//10
#         if(sum==mul):
#             yield i
#         i += 1
# for j in myFunction(10):
#     print(j)

# 3. Armstrong number between 10 to 1000

# print("Armstrong number between 10 to 1000")

# def myFunction(i):
#     while(i<=1000):
#         n = i
#         sum = 0
#         order = len(str(i))
#         while(n>0):
#             rem = n%10
#             sum = sum + (rem**order) 
#             n = n//10
#         if(i==sum):
#             yield i
#         i += 1
# for j in myFunction(10):
#     print(j)


# 4. Fibonacci series up to 1000

# print("Fibonacci series up to 1000")
# def myFunction():
#     a,b = 0,1
#     while(a<=1000):
#         yield a
#         a,b = b,a+b
# for j in myFunction():
#     print(j)


# 4.prime number between 10 to 1000

# print("prime number between 10 to 1000")
# def myFunction(i):
#     while(i<=1000):
#         n = i
#         flag = 0
#         for j in range(2,int(n**0.5)+1):
#             if(n%j==0):
#                 flag = 1
#                 break
#         if(flag==0):
#             yield i
#         i += 1
# for j in myFunction(10):
#     print(j)

# 5. neon number between 1 to 1000

# print("neon number between 1 to 1000")
# def myFunction(i):
#     while(i<=1000):
#         n = i
#         sq = n*n
#         sum = 0
#         while(sq>0):
#             rem = sq%10
#             sum = sum + rem 
#             sq = sq//10
#         if(n==sum):
#             yield i
#         i += 1
# for j in myFunction(1):
#     print(j)

# 6. perfect number between 10 to 1000
    
print("Perfect numbers between 1 to 1000:")

def myFunction(i):
    while(i<=1000):
        n = i
        sum = 0
        j = 1
        while j < n:
            if n % j == 0:
                sum+= j
            j += 1
        if n == sum:
            yield n
        i += 1
for j in myFunction(1):
    print(j)
    
