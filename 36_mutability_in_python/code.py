a = []
b = a
# -> the above example is called copy by reference and not copy by value

a.append(35)

print(a)
print(b)

print(id(a)) # -> same id for a and b
print(id(b)) # -> same id for a and b

c = []
d = [] 
# the above two list will point to different locations

print(c)
print(d)

print(id(c))
print(id(d))

t1 = ()
t2 = ()
# this above will have same address as it is immutable and python will try to save the space by pointing the t1 and t2 to empty ()

print(t1)
print(t2)

print(id(t1))
print(id(t2))

n1 = 12
n2 = 12
# this above will have same address as it is immutable and python will try to save the space by pointing the n1 and n2 to 12

print(n1)
print(n2)

print(id(n1))
print(id(n2))
