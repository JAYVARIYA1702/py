print("pattern:1")
# pattern:1
# 1
# 12
# 123
# 1324
# 13245
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
    
print("\n")

print("pattern:2")

# pattern:2
#      1
#     12
#    123
#   1234
#  12345   
for i in range(1,6):
    for k in range(5,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print(j,end="")
    print()
    
print("\n")
    
print("pattern:3")    

# pattern:3
# 1
# 22
# 333
# 4444
# 55555
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()
    
print("\n")
    
print("pattern:4")

# pattern:4
# 12345
# 1234
# 123
# 12
# 1
for i in range(1, 6):
    for j in range(1, 6 - i + 1):
        print(j, end="")
    print()
    
print("\n")
        
print("pattern:5")    

# 5
# 54
# 543
# 5432
# 54321
for i in range(1,6):
    for j in range(1, i + 1):
        print(j, end="")
    print()
    
print("\n")
    
print("pattern:6")

1
21
321
4321
54321
for i in range(1, 6):
    for j in range(i, 0, -1):
        print(j, end="")
    print()
    
print("\n")

print("pattern:7")

12345
12345
12345
12345
12345
for i in range(1, 6):
    for j in range(1,6):
        print(j, end="")
    print()

print("\n")

print("pattern:8")

# 12345
#  1234
#   123
#    12
#     1
for i in range(5,0,-1): 
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(1, i+1):
        print(j, end="")
    print()
    
print("\n")

print("pattern:9")
# 54321
#  5432
#   543
#    54
#     5
for i in range(5,0,-1): 
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(i, 0, -1):
        print(j, end="")
    print()

print("\n")

print("pattern:10")
# 5
# 45
# 345
# 2345
# 12345
for i in range(5,0,-1):
    # for k in range(i - 1):
        # print(" ", end="") 
    for j in range(i, 6):
        print(j, end="")
    print()

print("\n")

print("pattern:11")
#     1
#    121
#   12321
#  1234321
# 123454321
for i in range(1, 6):
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()
    
print("\n")
print("pattern:12")
#      *
#     * *
#    * * *
#   * * * *
#  * * * * *
for i in range(1, 6):
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
    
print("\n")
print("pattern:13")

# 1
# 10
# 101
# 1010
# 10101
for i in range(1, 6):
    for j in range(1, i + 1):
        if j % 2 == 0:
            print(0, end="")
        else:
            print(1, end="")
    print()
    
print("\n")
print("pattern:14")
# *****
# *   *
# *   *
# *   *
# *****
for i in range(1, 6):
    for j in range(1, 6):
        if i == 1 or i == 5 or j == 1 or j == 5:
            print("*", end="")
        else:
            print(" ", end="")
    print()

print("\n")

print("pattern:15")
# 1
# 11
# 121
# 1331
# 14641
for i in range(0, 5):
    num = 1
    for k in range(1,6):
        print(" ", end="") 
    for j in range(0, i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()


print("\n")
print("pattern:16")
#1
#24
#369
#4812
#51015
for i in range(1, 6):
    for j in range(1, i + 1):
        print(i * j, end="")
    print()
    

print("\n")
print("pattern:17")
# 1
# 23
# 456
# 78910
# 1112131415
num = 1
for i in range(1, 6):
    for j in range(1, i + 1):
        print(num, end="")
        num += 1
    print()
    
print("\n")
print("pattern:18")
#0
#01
#011
#0112
#01123
for i in range(0, 5):
    for j in range(0, i + 1):
        if j == 0 or j == 1:
            print(j, end="")
        else:
            print(j - 1, end="")
    print()
    
print("\n")
print("pattern:19")
#     *
#    * *
#   * * *
#  * * * *
# * * * * *
#  * * * *
#   * * *
#    * *
#     *
#top half
for i in range(1, 6):
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
#bottom half
for i in range(4, 0, -1):
    for k in range(5 - i):
        print(" ", end="") 
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

