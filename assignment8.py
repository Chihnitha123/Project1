#1)
list_of_tuples = [('a',1),('b',2),('c',3)]
d1 = {a:b for (a,b) in list_of_tuples}
print(d1)
print()


# #2)
# input1 = [1,2,3,4,4,4]
# d2 = {x:y for input1,input1.count() in input1}
# input1 = [1,2,3,4,4,4]
# d2 = {i:input1.count(i) for i in input1}
# print(d2)
# # for i in input1:
# #     print(input1.count(i))
# print()

# #3)
# list_with_duplicates = [1,2,2,3,4,4,5]
# s1 = {i for i in set(list_with_duplicates)} #s1 ={i for i in list_with_duplicates}
# print(s1)
# print()

# #4)Bitwise operators
# print(bin(50))
# a = 50>>1
# print(a)
# print(bin(20))
# b = 20<<2
# print(b)
# print(bin(-10))
# print(-10<<1)
# print(bin(-10))
# print(-10<<2)
# print()
# print(a|b)
# print()

# #5)
# name = 'QualityThought123'
# gmail = 'gmail.com'
# print(name,gmail,sep= '@')
# # gmail = 'gmail.com'
# # print(gmail)
# print()

#)
# name1 = input('Enter the value of :')
# gmail1 = 'gmail.com'
# print(name1,gmail1,sep = '@')
# print()

#6)sep attribute for two meaningful cases
# a = eval(input('Enter the value of:'))
# b = eval(input('Enter the value of b:'))
# print(a,b,sep = ' ')
# print(a,b,sep = ',')
# print()

# print(123,123,sep= ' ')
# print('Thankyou','Sorry',sep = '--')
# a = 'Thankyou'  
# b ='Sorry'
# print(a,b,sep = '--' )
# print()


input1 = {'a':10,'b':15,'c':78}
d1 = {x for x,y in input1.items() if y==max(input1.values())}
print(d1)


# for x,y in input1.items():
#     if y == max(input1.values()):
#         print(x)
    




# input1 = {'a':10,'b':15,'c':7}
# for (x,y) in input1.items(): 
#     print(y.sort())
    
    
    





