s = "demo"
# st = s.upper() #all charactor in capital letter

# st = s.lower() #all charactor in small letter

# st = s.split() #split by space

# st = s.replace("demo","hello") #replace demo with hello


# s = "My first word is {} and second word is {}"
# d1 = "demo"
# d2 = "test" 
# st = s.format(d1, d2)  #{} is placeholder


# st = s.find("e")  #search from left side

# st = s.count("e") #count of charactor

# st = s.index() #if string not found it will give error

# st = s.isalnum() #only alphabet and number

# st = s.isalpha() #only alphabet

# st = s.title() #first letter of each word is capital

# st = s.removeprefix() #if string not found it will return same string

# st = s.isascii() #all charactor in ascii value

# st = s.strip("d") #remove charactor from starting and ending

# st = s.center(11) #total length of string is 11 if string is less than 11 then it will add space before and after the string

# t = "dEmO" #all charactor in small letter
# st = t.casefold()

# t = "de\tmo" #\t for tab and \n for new line 
# st = t.expandtabs() #default tab space is 8

# st = s.encode() #string to bytes

# st = s.isascii()  #all charactor in ascii value

# st = s.isdecimal()  #only decimal value

# st = s.isdigit()  #only digit value

# st = s.isidentifier() #valid variable name

# st = s.islower() #all charactor in small letter

# st = s.isupper() 

# st = s.istitle() #first letter of each word is capital

# st = s.removeprefix("de") #if string not found it will return same string

# st = s.removesuffix("mo") #if string not found it will return same string

# st = s.rfind("e") #search from right side

# st = s.rindex("d") #if string not found it will give error

# st = s.rjust(10) #total length of string is 10 if string is less than 10 then it will add space before the string

# st = s.ljust(10) #total length of string is 10 if string is less than 10 then it will add space after the string

# st = s.partition("e") #search from left side

# st = s.rpartition("e") #search from right side

# st = s.swapcase() #upper to lower and lower to upper

# st = s.zfill(10) #total length of string is 10 if string is less than 10 then it will add 0 before the string

# st = s.capitalize() #first charactor in capital letter

st = s.zfill(8) #total length of string is 8 if string is less than 8 then it will add 0 before the string
print(st) 
