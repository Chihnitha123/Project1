# x = 'swiss'
# for i in x:
#     if x.count(i) == 1:
#         print(i)
        
# x = 'swiss'
# l1 = []
# for i in x:
#     if x.count(i) == 1:
#         l1.append(i)
# print(l1)
      
      
# l1 = [[[1,2],[3,4],[5,6]]]
# # print(l1[0][2][1])
# for i in l1:
#     for j in i:
#         for k in j:
#             if k % 2 == 0:
#                 print(k,'is Even')
#             else:
#                 print(k,'is Odd')


# l1 = [[1,2],[3,4],[5,6]]
# for i in l1:
#     for j in i:
#         if j % 2 == 0:
#             print(j,'is Even')
#         else:
#             print(j,'is Odd')
            
# print(sorted('asdfgtresdcfghytrd'))
# dict1 = {'u':10,'f':15,'r':7}
# l1 = []
# for a in dict1:
#     l1.append(a)
#     l1.sort()
# print(l1[0])


dict1 = {'i':10,'g':15,'f':7}
dict2= {x:y for x,y in sorted(dict1.items())}
for x in dict2:
    print(x)
    break

# print(dict2)



#4a)
# l1 = [1,2,3,4]
# l2 = [2,3,4,5]
# print(tuple(zip(l1,l2)))
            
            
# l1 =[1,2,3]
# l2 = ['a','b','c']
# l3 = []
# for a in l1:
#     for b in l2:
#         x =tuple(zip(a,b))
#         l3.append(x)
# print(l3)


# l1 = [1,2,3]
# l2 = ['a','b','c']
# l3 = [True,False,True]
# l4 = list(zip(l1,l2,l3))
# print(l4)


# l1 = [(1,'a'),(2,'b'),(3,'c')] 
# print(tuple(l1))

a = 'chihnitha'
print(a.encode())