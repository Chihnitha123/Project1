#1)
L1 = [100,200,300,300,400,400,500]
L2 = []
for x in L1:
    if x not in L2:
        L2.append(x)
print(L2)

#1)
L1 = [100,200,300,300,400,400,500]
print(list(set(L1)))
print()

#2)
# str = 'python'
# str.replace(i)

#3)
for n in range(10,0,-1):
    print(n,end = ',')
print()
    
#4)typecasting: it is used to convert one datatype to another datatype
#integer to float
# a = eval(input('Enter the number: '))
# print('conversion int to float: ',float(a))
# print()

# a = float(input('Enter the number: '))
# print('conversion int to float: ',(a))
# print()


#float to integer
# b = eval(input('Enter the float value: '))
# print(int(b))
# print()

# b =float(input('Enter the float value: '))
# print(int(b))
# print()

#string to integer
# c =  eval(input('Enter the string value: '))
# for x in c:
#     print(chr(c))


#int to str
# c =int(input('Enter the int value: '))
# print(str(c))      
# print()

#int to str
# c= eval(input('Enter the int value:'))
# d = str(c)
# print(d)

#complex to string
# e = complex(5,3)
# a = str(e)
# print(a)
# print(type(a))

# f = eval(input('enter the complex number:'))
# g= str(f)
# print(g)
# print(type(g))

# h = complex(input('enter the complex number: '))
# i = str(h)
# print(i,type(i))

#5)logical operator and assignment operator
# x = input('enter the str1: ')
# y = input('enter the str2: ')
# if x[0] == 'a' and y[0] == 'c':
#     print('you are cute')
# else:
#     print('nope')
    
x = eval(input('enter the str1: '))
first = x[0]
if first.isdigit():
    print('numbers')
elif first.isalpha():
    print('alphabets')
else:
    print('other characters')
    
name = 'chihni'
age = 22
place = 'hyd'
if name== 'chihni' and age==21 or place=='hyd':
    print('valid case')
else:
    print('invalid')
    

    