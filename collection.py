# list => multiple value collection [mutable [changes]]
# tuple => immutable [changes not possible]
# set => unique 
# dictionary => key value pair {"key" : "value"}

# =========> list function <========

# a = [234,12,12,23,34]
# c = [1,2,3]
# a.append(90)
# a.sort()
# a.sort(reverse=True)
# a.reverse()
# a.remove(12)
# a.insert(1,1000)
# a.clear()
# b = a.copy()
# print(b)
# st = a.count(12)
# st = a.index(23)
# a.pop(2)
# print(a)
# a.extend(c)
# print(a)

# ========> tuple => immutable [changes not possible] <========

# t = (12,2,345,2)
# print(t[0])
# for i in t:
#     print(i)

# st = t.count(2)
# print(st)
# st = t.index(345)
# print(st)

# ========> set => unique <=========

# s = {12,23,34}
# t = {23,15,12}
# print(s)
# for i in s:
#     print(i)

# s.add(90) #add value
# s.discard(12) #if value not found it will not give error
# s.remove(23) #if value not found it will give error
# s.pop()   #it will remove random value
# s.clear()     #it will clear all value
# s.copy()  #it will copy all value
# s.difference(t)   #for non coomon number output
# s.intersection(t) #for coomon number output
# print(s)  

# s = {12, 23, 34}
# t = {23, 15, 12}
# st = s.intersection(t) # for coomon number output
# print(st)

# s = {12, 23, 34}
# t = {23, 15, 12}
# u = {50, 60}
# st = s.isdisjoint(t) # if both set have no coomon number then it will return true otherwise false
# ut = s.isdisjoint(u) # if both set have no coomon number then it will return true otherwise false
# print(st) # op=true 
# print(ut) # op=false

# s = {12, 23}
# t = {12, 23, 34, 45}
# ss = s.issubset(t) # if all value of set s is present in set t then it will return true otherwise false
# st = t.issubset(s) # if all value of set t is present in set s then it will return true otherwise false
# print(ss)  # Output: True
# print(st)  # Output: False

# ========> dictionary => key value pair {"key" : "value"} <=======

d = {"name" : "demo" , "age" : 23}
# print(d)
# for i in d.items():
#     print(i)

# d.clear() #clear all value
# d.pop("name") #it will remove key value pair
# st = d.keys() #list of all keys
# st = d.values() #list of all values
# st = d.setdefault(2) #if key not found it will add key with none value
# print(st) 
# print(d)
# st = d.update()   #it will update existing key value pair or add new key value pair
# print(st)
# print(d)
# st = d.popitem() #it will remove last key value pair
# print(st)
# print(d)
# st = d.fromkeys(["x","y"],"hello") #it will create new dictionary with given key and value
# print(st)
# print(d)
