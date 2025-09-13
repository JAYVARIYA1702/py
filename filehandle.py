# r , w , a ,r+ , w+ , a+

file = 'cdmi.txt'

# a = open(file , 'r') 
# print(a.read())
# a.close() 

# a = open(file , 'w')  
# a.write(" This is w mode")    
# a.close()

# a = open(file , 'a')  
# a.write("This is a mode")
# a.close()

# a = open(file , 'r+')
# print(a.read())
# a.write(" This is r+ mode")
# a.close()

# a = open(file , 'w+')
# a.write("This is w+ mode")
# a.seek(0)
# print(a.read())
# a.close()

a = open(file , 'a+')
a.write("This is a+ mode")
a.seek(0)
print(a.read())
a.close()