'''import time
str1 = "hello world"
print(str1)
print("Uppercase: ",str1.upper())           #uppercase
print()
print('Titlecase: ' ,str1.capitalize())     #capitalize
print()
print('Titlecase: ' ,str1.title())          #capitalize
print()
print('Swapcase: ' ,str1.swapcase())        #swapping  upper to lower and lower to upper
print()
print('End of an application')'''


# import time
# st1 = "core,python"
# print(st1)
# print()
# a = st1.split(',')          #spitting on basis of ,         result is in list
# print('Splitting: ',a)
# print()
# print(tuple(a))             #converts into tuple
# st2 = "core","python"
# print(st2)
# print('Joining: ',st2[0]+ ' ' +st2[1])     #concatenate using indexes
# print()
# print(','.join(st2))                       # joining on the basis of ,
# print()
# time.sleep(2)
# print('End of an application')
 

'''import time
str1 = 'Wednesday-Thursday'
print(str1)
print()        
print(str1[2:17:2])                      # slicing
time.sleep(2)
print('End of an application')'''

'''import time
fruits = ['apples','bananas','oranges']
numbers1_5 = [1,2,3,4,5]
days = ['monday','tuesday','wednesday','thursday','friday','saturday']
list1 = ['one', 1, 1.00, True]                                   #different examples for list
print(fruits)                           
print(numbers1_5)
print(days)
print(list1)
time.sleep(2)
print('End of an application')'''

# import time
# fruits = ['apples','bananas','oranges']
# fruits.append('cherries')                     #append(value)   takes one value
# print(fruits)                                 # adding last element to the list
# print()
# fruits.pop(1)                                 # poping with an index
# print(fruits)                                 # removing at that index
# print()
# fruits.pop()                                  #poping -> pop()
# print(fruits)                                 #removing last element
# print()
# fruits.insert(0,'mangoes')                    #insert(index,value)
# print(fruits)                                 #insert a value to that index
# print()
# fruits.remove('apples')                       #remove(value)                    
# print(fruits)                                 # remove that paricular item
# print()
# a = fruits.index('mangoes')                   #index(value) -> index of that value
# print(a)                                      #for indexing we should assign to a variable and print that variable
# print()                                       
# flowers = ['rose','lily']                   
# fruits.extend(flowers)                        #list1.extend(list2)
# print(fruits)                                 #list1 items are extended with list2 items
# print()
# b = fruits.copy()                             #copy()
# print(b)                                      #copying the elements to another list
# print()
# c = fruits.count('rose')                      #count(value)
# print(c)                                      #counting the elements
# print() 
# fruits.sort()                                 #sort()
# print(fruits)                                 #sorting the elements with ascending order
# print()
# fruits.reverse()                              #reverse()
# print(fruits)                                 ##reverse the elements in the string
# print()
# print(fruits[3])                              #indexing
# print()
# print(fruits[2:])                             #slicing
# print()
# fruits.clear()                                #clear()
# print(fruits)                                 ##remove all the items from the list
# print()
# time.sleep(2)
# print('End of an application')


# import time
# days = ('monday','tuesday','wednesday','thursday')
# print(days)
# print()
# print(type(days))
# print()
# T1 = (1,)
# print(T1)
# print()
# print(type(T1))
# print()
# T2 = ()
# print(T2)
# print()
# print(type(T2))
# print()
# T3 = (100)
# print(T3)
# print()
# print(type(T3))
# print()
# T4 = 1,
# print(T4)
# print()
# print(type(T4))
# print()
# T5 = tuple()
# print(T5)
# print()
# print(type(T5))
# print()
# time.sleep(2)
# print('End of an application')


# import time
# tuple1 = ('a','b','c','d','a','d','e')
# print(tuple1[0])                     #indexing
# print()
# print(tuple1[:3])                    #slicing
# print()
# counting = tuple1.count('d')         #count(value)
# print(counting)                      #counting the elements in the tuple
# print()
# print(tuple1.index('d'))             #index(value) -> index of that value , if it has more than one values bydefault 1 st index 
# print()
# tuple2 = (1,2,3,4)
# a,b,c,d = tuple2
# print(a,b,c,d)
# print(a)
# print(b)
# print(c)
# print(d)
# print()
# time.sleep(2)
# print('End of an application')


import time
st1 = 'Hello World'
print(st1.strip())
print()
st2 = "world is amazing"
print(st2.replace("world","python"))
print()
st3 = "Hello World World"
print(st1.count("World"))
print()
print("Ends...")
print("Take input from user")
time.sleep(2)
print('End of an application')

# write a python script to differentiate between List and Tuple?