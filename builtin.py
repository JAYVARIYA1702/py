#1. Python abs() Function

# x = abs(1+5j) # absolute value of complex number
# print(x)

# 2. Python min() and max() Function

# a = [1,2,3,4,5]
#b = [6,7,8,9,10]

#print(max(a)) # maximum element
#print(min(a)) # minimum element
#print(sum(a)) # sum of all elements
#print(max(b)) # maximum element
#print(min(b)) # minimum element

# 3. Python bin() Function

# print(bin(10)) # binary representation
# print(oct(5)) # octal representation

# 4. bool() Function

# x = 10
# y = 10
# print(bool(x==y)) # True
# z = "creative design"
# print(bool(z!=y)) # True

#statements are true or false based on the condition. 
# It returns True or False.


# 5. Python sum() Function

# a = sum([1,2,3,4,5]) # sum of all elements
# print(a)

# a = sum([1,2,3,4,5],10) # 10 is added to the sum of list elements
# print(a)

# a = sum((1,2,3,4,5),10) # tuple
# print(a)

# a = sum([1+5j,2+5j,3+5j]) # complex number
# print(a)

# a = sum([1+2j,2+3j,3+4j],10+5j) # complex number with start value
# print(a)

# a = sum(1+2j,2,1.5-2j) # TypeError: sum() can't sum complex numbers
# print(a)

# 6. Python float() Function

# print(float(10)) # integer to float

# print(float(10.5)) # float to float

# print(float("10.5")) # string to float 

# print(float("-10")) # string to float # negative value

# print(float(" -17.15\n")) # string to float

# 7. Python format() Function

# d, f and b are a type of format specifier

#integer
# print(format(10,'d')) # decimal format

#float argument
# print(format(10.5,'f')) # float format

#binary format
# print(format(10,'b')) # binary format

# left align
# print(format(10,'<5d')) # left align

# right align
# print(format(10,'>5d')) # right align

# center align
# print(format(10,'^5d')) # center align

#place sign
# print(format(-10,'=5d')) # place sign

#plus sign
# print(format(10,'+5d')) # plus sign

#space sign
# print(format(10,' 5d')) # space sign

#minus sign
# print(format(-10,'-5d')) # minus sign

#comma sign
# print(format(1000000,'0,d')) # comma sign

#underscore sign
# print(format(1000000,'0_d')) # underscore sign

#Converts the value into the corresponding unicode character
# print(format(65,'c')) # unicode character

#Decimal format
# print(format(65.12345,'.2f')) # decimal format
#percentage
# print(format(0.25,'%')) # percentage
# 

# 8. Python pow() Function

# print(pow(4, 2)) 

# negative x, positive y
# print(pow(-4, 2))

# positive x, negative y (x**-y)
# print(pow(4, -2)) 

# negatuve x, negative y
# print(pow(-4, -2))

# with three parameters

# x = 10
# y = 3
# z = 7
# print(pow(x, y, z)) # (x**y)%z


# 9. Python eval() Function.

# a=2+3-4+(5*6)
# print(a)


# 10. Python slice() Function


# Python slice() function example
# Calling function
# str1 = "Creative Multimedia"
# slic = slice(0,15,3) # returns slice object
# slic2 = slice(-1,0,-3) # returns slice object
# # We can use this slice object to get elements
# str2 = str1[slic]
# str3 = str1[slic2] # returns elements in reverse order
# # Displaying result
# print(str2)
# print(str3)

# 11.divmod() function

# x = divmod(10,3) # returns tuple (quotient, remainder)
# print(x)

# 12.ord() function

# x = ord('h') # returns ASCII value of character
# print(x)

# 13.Round() function 

# x = round(10.70) # returns nearest integer
# print(x)

# 14. sorted() function

# t = (5,3,1,4,2,8,6,7,0) # tuple
# print(sorted(t,)) # returns sorted list

# 15.bool() function

# x = bool(0) # 0 is False
# print(x)

# x = bool(1) # 1 is True
# print(x)

# x = bool(2) # any non-zero value is True
# print(x)