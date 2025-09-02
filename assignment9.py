#1)

a = {12,12,13,14,12}
b = {12,12,13,14,12,12}
print(id(a))
print(id(b))
print('not equality operator')
print(a==b)
print(a != b)
print(not(a==b))
print('is not operator')
print(a is  b)
print(a is not b)
print(not(a is b))
print()

x = {'one':1,'two':2}
y = {'one':1,'two':2}
print(id(x))
print(id(y))
print('equality operator')
print(x == y)
print(x != y)
print(not(x==y))
print('is not operator')
print(x is  y)
print(x is not y)
print(not(x is y))
print()

#2)a)
numbers = [3,5,45,97,32,22,10,19,39,43]
even_numbers = [x for x in numbers if x % 2 == 0]  #list comprehension
print(even_numbers)
even_numbers = {x for x in numbers if x % 2 == 0}  #set comprehension
print(even_numbers)
print()

#2)b)
list = [2,3.75,.04,59.354,6,7.7777,8,9]
integers = [x for x in list if type(x)!= float]
print(integers)
print()

#)
list = [2,3.75,.04,59.354,6,7.7777,8,9]
l1 = []
for x in list:
    if type(x) == int:
        l1.append(x)
print(l1)
print()

#3)
String1 = "I am Python FullStack Developer"
no_of_spaces = [x for x in String1 if x.count(' ') ]

print(no_of_spaces.count(' '))
print()

#4)
sentence = 'On a summer day somner smith went simming in the sun and his red skin stung'
more_than_4 = [x for x in sentence if len(x)>4]
print(more_than_4)