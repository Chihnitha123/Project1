# T1 = ('H','E','L','L','O',' ','W','O','R','L','D')
# list1 = list(T1)
# print(list1[0:])
# str1 = str(T1)
# print(str1)
# print()
# print(''.join(T1))
# print()

# #2)Method 1
# Tuple = (9,1,5,12,0,10,8)
# List = list(Tuple)
# print(List)
# List.sort()
# print(tuple(List))
# print()

# #Method2
# Tuple = (9,1,5,12,0,10,8)
# sorted_tuple = sorted(Tuple)
# print(tuple(sorted_tuple))
# print()

# #3)
# tup1 = (1,2,3)
# tup2 = (3,4,5)
# tup3 = tup1 + tup2
# print(set(tup3))
# print()

# # #4)
# # x = eval(input('Enter the number: '))
# # if x[0:] == x[::-1]:
# #     print(x,'is palindrome')
# # else:
# #     print(x,'is not palindrome') 
# # print()    
    
# #5)
# # L1 = [1,2,3,4,5]
# # L2 = [4,5,6,7,8]
# # S1 = set(L1)
# # S2 = set(L2)
# # print(S1.intersection(S2)) 
# # print()

# # #6)a)i)
# # l1 = [100,200,300,400,500]
# # l2 = [400,500,600,700,800,900]
# # l3 = []
# # for a in l1:
# #     if a in l2:
# #         l3.append(a)
# # print(l3)
# # print()

# # #6)a)ii)
# t1 = (100,200,300,400,500)
# t2 = (400,500,600,700,800,900)
# n=[]
# for a in t1:
#     if a in t2:
#        n.append(a)
# print(tuple(n))
      
# #print(a)

# # #6)b)i)
# lst1 = [100,200,300,400,500]
# lst2 = [400,500,600,700,800,900]
# # # #lst3 = lst1 + lst2
# # # # lst3 = []
# # # # for a in lst1:
# # # #     if a == lst2:
# # # #        pass
# # # #     else:
# # # #         lst3.append(a)
# # # # print(lst3) 
# lst3 = []      
# for a in lst1:
#     if a not in lst2:
#        lst3.append(a)
# print(lst3 + lst2)
# print()

# # #method2
# # ls1 = [100,200,300,400,500]
# # ls2 = [400,500,600,700,800,900]
# # ls3 = ls1 + ls2
# # print(ls3)
# # for a[x] in ls3:
# #     if a in ls[(range(x,len(x+1)))]:
# #         print(a)

# #6)b)ii)
# tuple1 = (100,200,300,400,500)
# tuple2 = (400,500,600,700,800,900)
# n = []
# for i in tuple1:
#     if i not in tuple2:
#         n.append(i)
# print(tuple(n)+ tuple2)
# print()

# #7)
# import time
# D1 = dict(Pid = 101,Pname = 'RedmiNote8',Company = 'mi',Price = 17000)
# print(D1)
# print(D1.keys())
# print()
# print(D1.values())
# print()
# print(D1.items())
# print()
# for x in D1.keys():
#     print(x)
# print()
# for y in D1.values():
#     print(y)
# print()
# for z in D1.items():
#     print(z)
# print()
# for a, b in D1.items():
#     print(a,b)
# print()
# time.sleep(1)
# print('End of an application')
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# print(D1)
# print()
# print(type(D1))
# D1.clear()
# print('clear: ',D1)
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# D2 = D1.copy()
# print('copying D1 to D2: ',D2)
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# print(D1.popitem())
# print('popitem is used for index: ',D1)
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# print(D1.pop('Pname'))
# print('poping by using keys: ',D1)
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# print('Pid is: ',D1.get('Pid'))
# print('Pid is: ',D1['Pid'])
# print()

# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# D1.update({'Performance': 'Better','Warranty': 2})
# print(D1)
# print()
# print()

# # sorted in ascending order
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# D2 = sorted(D1)
# print(D2)
# print()
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}.items()
# D2 = sorted(D1)
# print(D2)
# print()
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}.keys()
# D3 = sorted(D1)
# print(D3)
# print()
# D1 = {'Pid' : '101', 'Pname' : '123','Company' : '345', 'Price' : '17000'}.values()
# D4 = sorted(D1)
# print(D4)
# print()
# print()

# # sorted in descending order
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}
# D2 = sorted(D1,reverse = True)
# print(D2)
# print()
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}.items()
# D2 = sorted(D1,reverse = True)
# print(D2)
# print()
# D1 = {'Pid' : 101, 'Pname' : 'RedmiNote8','Company' : 'mi', 'Price' : 17000}.keys()
# D3 = sorted(D1,reverse = True)
# print(D3)
# print()
# D1 = {'Pid' : '101', 'Pname' : '123','Company' : '345', 'Price' : '17000'}.values()
# D4 = sorted(D1,reverse = True)
# print(D4)
# print()

# for x in range(11):
#     if x % 2==1:
#         print('odd')
#         break
#     else:
#         print('e')

a = [1,2,2,3,3]

for i in a:
    if a.count(i)>1:
        a.remove(i) 
print(a)
   
# a = [1,2,2,3,3]
# a.
# b = [i for i in a if i not in a]
# print(b)

