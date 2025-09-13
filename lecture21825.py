# pass

# a = 12

# if a>20:
#     pass
# else:
#     print("no")

# break => stop

# for i in range(1,11):
#     if i==5:
#         break
#     print(i)


# continue => skip

# for i in range(1,11):
#     if i==5:
#         continue
#     print(i)


# collection
# list => multiple value collection [mutable [changes]]
# tuple => immutable [changes not possible]
# set => unique 
# dictionary => key value pair {"key" : "value"}

# list function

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


# t = (12,2,345,2)
# print(t[0])
# for i in t:
#     print(i)

# st = t.count(2)
# print(st)
# st = t.index(345)

# s = {12,23,34}
# t = {23,15,12}
# print(s)
# for i in s:
#     print(i)

# s.add(90)
# s.discard(12)
# s.remove(23)
# s.pop()
# s.clear()
# s.copy()
# s.difference(t)
# s.intersection(t) #for coomon number output
# print(s)

# s = {12, 23, 34}
# t = {23, 15, 12}
# st = s.intersection(t)
# print(st)

# s = {12, 23, 34}
# t = {23, 15, 12}
# u = {50, 60}
# st = s.isdisjoint(t)
# ut = s.isdisjoint(u)
# print(st) # op=true
# print(ut) # op=false

# s = {12, 23}
# t = {12, 23, 34, 45}
# ss = s.issubset(t)
# st = t.issubset(s)
# print(ss)  # Output: True
# print(st)  # Output: False

d = {"name" : "demo" , "age" : 23}
# print(d)
# for i in d.items():
#     print(i)

# d.clear()
# d.pop("name")
st = d.keys()
st = d.values()
print(st)