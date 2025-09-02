#1)a)
fs = ([1,2,3,4])
fs2 = ([3,4,5])
print(fs)
print(fs2)
l1 = list(fs)
l2 = list(fs2)
print(l1)
print(l2)
print()

#)
s1 = {1,2,3,4}
f1 = frozenset(s1)
print(f1)
print(type(f1))
print()

#1)b)method1
fs = ([1,2,3,4])
fs2 = ([3,4,5])
m = []
for x in fs:
    if x in fs2:
        m.append(x)
print(frozenset(m)) 
print() 

#method2
fs = ([1,2,3,4])
fs2 = ([3,4,5])  
fset = frozenset(fs)
fset2 = frozenset(fs2)
s11 = fset.intersection(fset2)
print(s11)
print()

#2)method1
fs = ([1,2,3,4])
fs2 = ([2,3])
frozen1 = frozenset(fs)
frozen2 = frozenset(fs2)
fs3 = []
for y in frozen1:
    if y not in frozen2:
        fs3.append(y)
print(frozenset(fs3))
print()

#method2
fs = ([1,2,3,4])
fs2 = ([2,3])
frozen1 = frozenset(fs)
frozen2 = frozenset(fs2)
print(frozen1.difference(frozen2))
print()

#3)
l1 = [65,66,67,68]
b1 = bytearray(l1)
print(b1)
print(type(b1))
print(*b1)
print()

#4)method1
l2 = [65,66,67,68,69]
b2 = bytearray(l2)
print(b2)
z = b2[1:4]
print(type(b2))
print(z)
# print(*b2[1:4])
# print(type(*b2))
print(*z)
print()

#method2
b1 = bytearray(b'ABCDE')
print(b1)
print(*b1)
print(*b1[1:4])      #doubt
print()

# l1 = [1,2,34]
# b = l1[0:]
# print(b)

#method3
b1 = bytearray(b'ABCDE')
print(b1)
a = b1[1:4]
print(*a)
print()

#5)
bytea1 = bytearray(b'ABC')
bytea2 = bytearray(b'DEF')
#print(*bytea1.extend(*bytea2))
l1 = list(bytea1)
l2 = list(bytea2)
l1.extend(l2)
print(bytearray(l1))
print()

#6)a)i)
ba = bytearray(b'Python')
print(ba)
print(type(ba))        #we should also convert into list
print(len(ba))
print()

#6)a)ii)
ba = bytearray(b'Python')
la = list(ba)
print(len(la))
print()

#6)b)i)
ba = bytearray(b'Python')
ba.clear()
print(ba)
print()

#6)b)ii)
ba = bytearray(b'Python')
la = list(ba)
la.clear()
print(bytearray(la))
print()

#7)
ba1 = b'hello world'
print(ba1.split( ))   #we also assign to another variable
print()
#print(a)
# sa1 = str(ba1)
# b = sa1.split(' ')
# print(b)

#8)
ba2 = b'python'
print(ba2.upper())
print()




