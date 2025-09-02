# l = [1,2,3,4,5,6,7,8,9,10]
# s = list(map(lambda x:x**2,l))
# print(s)
# c = list(map(lambda x: x**3,l))
# print(c)

# l = list(range(1,11))
# s = list(map(lambda x:x**2,l))
# print(s)
# c = list(map(lambda x: x**3,l))
# print(c)

# str = input('Enter the string:')
# s = lambda x:True if x[0] == 'c' else False 
# print(s('chihnitha'))



    
# def fibonacci():
#     l1 = 0
#     l2 = 1
#     l3 = 0 
#     for i in range(11):
#         l1 = l2
#         l2 = l3
#         l3 = l1+ l2
#         # l1 = l2
#         # l2 = l3
#         print(l3)
# fibonacci()

# n = int(input('Enter the number:'))
# s = lambda x,y: x+y 
# s+=1
# for x in range(n):
#     print(s(0,1))
    

# l1 = [1,2,3,5,7,8,9,10]
# l2 = [1,2,4,8,9]
# # l3 =  l1 +l2
# l4 = list(filter(lambda x: x in l1,l2))
# print(l4)
# l5 = list(filter(lambda x: x not in l1,l2))  
# print(l5)
# l6 = list(filter(lambda x: x not in l2,l1))  
# print(l6)


# l1 = [1,2,3,5,7,8,9,10]
# l = len(list(filter(lambda x:x % 2 ==0,l1)))
# print(l)


# l1 = [1,2,3,5,7,8,9,10]
# l = len(list(filter(lambda x:x % 2 ==1,l1)))
# print(l)


# l = ['monday','tuesday','wednesday','thursday','friday', 'saturday','sunday']
# l2 = list(filter(lambda x:len(x)==6,l))
# for a in l2:
#     print(a)

# l1 = [1,2,3]
# l2 = [4,5,6]
# l = list(map(lambda l1,l2:l1+l2,l1,l2))
# print('Result: after adding two list')
# print(l)

# list1 = [19,65,57,39,152,639,121,44,90,190]
# l1 = list(filter(lambda x:x % 19 ==0 or x % 13 == 0,list1))
# print(l1)


# list1 = [1,2,3,4,5,6,7,8,9,10]
# list2 = [2,4,6,8]
# l = list(filter(lambda x: x not in list2,list1))
# print(l)

# l1 = ['Red','Green','Blue','White','Black']
# l = list(map(lambda x: x[::-1],l1))
# print(l)

def reverse(x):
    l = []
    for i in x:
        a = i[::-1]
        l.append(a)
    print(l)
reverse(['Red','Green'])