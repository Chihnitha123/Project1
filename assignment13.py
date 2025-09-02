# a = {'one':1,'two':2,'three':3}
# b = a.keys()
# print(b)
# a['four'] = 4
# print(a)
# print(b)

# x ={1,2,3}
# y = {2,3,4}
# print(x&y)  # & -> intersection
# print(x|y)  # | -> union
# print(x-y)  # - -> difference

# a = 0.1 +0.2
# print(a)
# b = 0.3
# print(b)
# print(a==b)

# a = [1,2,3]
# b =[a,a]
# print(b)
# a.append(4)
# print(b)

# a = {1:[1,2,3]}
# b = a.copy()
# b[1].append(4)
# print(a)

a = []
print(a ==a)
print(a is a)
print(a == [])
print(a is [])

a = [1,2,3]
a = b
b.append(4)
print(a)
print(b)