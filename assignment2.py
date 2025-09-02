#1)
a = 'String Slicing'
print(a[:])
print(a[::])
print(a[0:])              
print(a[:14])                 #-14 -13 -12 -11 -10 -9  -8  -7  -6  -5  -4  -3  -2  -1
print(a[::1])                 # S   t   r   i   n   g       S   l   i   c   i   n   g
print(a[-14:])                # 0   1   2   3   4   5   6   7   8   9   10  11  12  13
print(a[:0])
print()
print(a[2:6:1])
print(a[-12:-8:1])
print(a[-12:6:1])
print(a[2:-8:1])
print()
print(a[7:11:1])
print(a[-7:-3:1])
print(a[-7:11:1])
print(a[7:-3:1])
print()
print(a[::-1])
print(a[-1:-15:-1])
print(a[:-15:-1])
print(a[-1::-1])
print()
print(a[7::])
print(a[-7::1])
print(a[-7:14:1])

#2)Perform slicing for the given string 'Python Fullstack' to print empty (10 cases)
st2 = 'Python Fullstack'
print(st2[-14:-9:-1])
print(st2[2:6:-1])
print(st2[-14:6:-1])
print(st2[2:-10:-1])                      #-16 -15 -14 -13 -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1
print(st2[-6:-10:1])                      # P   y   t   h   o   n       F  u  l  l  s  t  a  c  k  
print(st2[10:6:1])                        # 0   1   2   3   4   5   6   7  8  9  10 11 12 13 14 15
print(st2[10:-10:1])
print(st2[-6:6:1])
print(st2[0:6:-2])
print(st2[-1:-16:1])

#3)How many rules to create an identifier/variables.Write the code for each rule?
#rule1
#lowercase,uppercase,numbers with underscore

import time
success_123 = 'Python'
print(success_123)
print()
print('The id is: ',id(success_123))
print()
print('The datatype is: ',type(success_123))
print()
time.sleep(2)
print('End of an application')

#rule2 -> should not start with number

# import time
# 90abcd= 123 
# print(90abcd)
# print()
# print('The id is: ',id(90abcd))
# print()
# print('The datatype is: ',type(90abcd))
# print()
# time.sleep(2)
# print('End of an application')

#rule3 -> it should be any length
import time
____________ ='chihnitha'
print(____________)
print()
print('The id is: ',id(____________))
print()
print('The datatype is: ',type(____________))
print()
print('End of an application')

#rule4 -> Python can be case sensitive and case insensitive
import time
name = 'chihnitha'
NAME = 'parinitha'
print(name)
print(NAME)
print(id(name))
print(id(NAME))
print()
time.sleep(2)
print('End of an application')

#rule5 -> AN identifier/variable should not start with reserved keyword (35)
import time
import keyword 
print(keyword.kwlist)
print()
print('End of an application')

#2)
import time
Nonlocal = 'Hyderabad'
print('The value is: ',Nonlocal)
print()
print('The id is: ',id(Nonlocal))
print()
print('The datatype is: ',type(Nonlocal))
print()
time.sleep(2)
print('End of an application')

# import time
# nonlocal = True
# print('The value is: ',nonlocal)
# print()
# print('The address is: ',id(nonlocal))
# print()
# print('The datatype is: ',type(nonlocal))
# print()
# time.sleep(2)
# print('End of an application')

#How many Fundamental Data types are there to convert fundamental data type a=200 ?

import time
a = 200
print(float(a))
print()
print(str(a))
print()
print(complex(a))
print()
print(bool(a))
print()
time.sleep(2)
print('End of an application')

# Write 10 meaning full use for List, Tuple, Set, Dictionary Datatypes
import time
list1 = ['a','b','c','d']
print(list1)
print()
list1.append('e')
print('appending e to the list: ',list1)
print()
list1.copy()
print('copying list: ',list1)
print()
list2 = list1.copy()
print('copying list1 to list2: ',list2)
print()
list1.remove('c')
print('removing c element:',list1)
print()
list1.pop()
print('poping the last element:',list1)
print()
d = sorted(list1)                   #some_variable = sorted(list_name)
print('sorted list: ',d)            #print(some_variable)
print()
a = list1.index('b')
print('index of b: ',a)
print()
list1.insert(3,'b')
print('inserting b to the 3rd index: ',list1)
print()
b = list1.count('b')
print('counting b value: ',b)
print()
list1.sort()
print('sorting the list using sort method: ',list1)
print()
list1.reverse()
print('reversing the list: ',list1)
print()
print('reversing the string by slicing: ',list1[::-1])
print()
del list1[2]
print('deleting the list by del with index 2: ',list1)
print()
del list1
#print('deleting all the elements: ',list1)     # This will raise an error because my_list no longer exists
list6 = ['orange','banana','cherry','kiwi']
list6.sort(reverse= True)
print('sorting the descending order on the basis of alphabet: ',list6)
print()
list7 = ['banana','cherry','kiwi','orange']
list7.sort(key = len)
print('sorting on the basis of len: ',list7)
print()
list8 = ['banana','cherry','kiwi','orange','apple']
list8.sort(key = len,reverse = True)
print('length descending order: ',list8)
print()
list5 = ['chihnitha','21','python','1_00_00_000','Software employee']
list5.sort()     # if the list elements are strings with numbers(it doesnot follow length it considers first element only)
print('sorting the strings first numbers then uppercase and lowercase:',list5)
print()
time.sleep(2)
print('End of an application')

#tuple
import time
tuple1 = (100,200,300,400)
print(tuple1)
print(type(tuple1))
print()
tuple2 = ()
print(type(tuple2 ))
print()
tuple3 = (123,)
print(type(tuple3))
print()
tuple4 = tuple()
print(type(tuple4))
print()
tuple5 = ('chihnitha',21,'python',1_00_00_000,'Software employee')
print(type(tuple5))
print()
for a in tuple5:
    print(a)
print()
print(tuple1.count(100))
print()
print(tuple1.index(300))
print()
print(max(tuple1))
print()
print(min(tuple1))
print()
print(len(tuple1))
print()
xyz = (100)
print(type(xyz))
print()
# tuple1[0]= 1000
# print(tuple1)             #tuple does not support item assignment
time.sleep(2)
print('End of an application')

#set
import time
set1 = set()
print(set1)
print(type(set1))
print() 
set2 = {'chinni'}
print(set2)
print(type(set2))
print()
set3 = {100,}
print(set3)
print(type(set3))
print()
set4 = {'chihni',21,'python',10000}
print(set4)
print(type(set4))
print()
set5 = {123,456,789,000}
for a in set5:
    print(a)
print(set5)
print(type(set5))
print(set5.add('chihnitha'))
print()
set6 = {'chih','pari','rapelli'}
set6.pop()
print('removing last element: ',set6)
set7 = {'1','2','3','4'}
set7.remove('3')
print('removing 3 from set:',set7)
print()
set8 = {1,2,3}
set8.clear()
print(set8)
print()
set9 = {10,11,12}
set10 = set9.copy()
print(set10)
set11 = {12,13,14,15,16,13,15}
# print(set11)
# set11[0] = 13
# print(set11)
print()
time.sleep(2)
print('End of an application')

#dictionary
import time
dict1 = {}
print(dict1)
print(type(dict1))
print()
dict2 = dict()
print(dict2)
print(type(dict2))
print()
dict3 = {'one':1,'two':2,'three':3}
print(dict3)
print(type(dict3))
print()
dict3 = {'one':1,'two':2,'three':3,'one':10}
print(dict3)
print(type(dict3))
print()
dict4 = {'one':1,'two':2,'three':3,'five':1}
print(dict4)
print(type(dict4))
print()
dict5 = {'kings':12,'queens':13,'jacks':14}
dict5['ace'] = 15
dict5['sari'] = 'yellow'
print(dict5)
print(dict5.keys())
print(dict5.values())
print(dict5.items())
for keys in dict5.keys():
    print(keys)
print()
for values in dict5.values():
    print(values)
print()    
for key,values in dict5.items():
    print(keys,'--',values)
print()    
for key_value in dict5.items():
    print(key_value)
print() 
dict6 = dict5.clear()
print(dict6)
dict5.clear()
print(dict5)
print()
time.sleep(2)
print('End of an application')

#In python How many keywords are there to print the Keyword in console?
import time
import keyword as ihub
keywords = ihub.kwlist
print('python keywords: ',keywords)
print('no.of keywords: ',len(keywords))
print()
time.sleep(2)
print('End of an application')

#How many ways to comment the code in python?
#single line comments
print('Hello World!')   #single line comment

#multi line comments
"""
This is a multi-line comment.    
It can span multiple lines.      
"""
print('Hello World!')           #multiple line comments  ''' ''' or """ """

#)
str1="I Love India"
print(str1[0::2])
#print(str1[0::0])
print(str1[4:15:2])
print(str1[-1:-9])
print(str1[-13:-1:2])
print(str1[-5:2])
print(str1[-15:-4:3])