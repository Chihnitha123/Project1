# def minimum(a,b):
#     if a < b:
#         return a
#     else:
#         return b
# if __name__ == "__main__":
#     print(minimum(2,4))
#     print(minimum(-1,-4))

# def maximum(a,b):
#     if a > b:
#         return a
#     else:
#         return b
# if __name__ == "__main__":
#     print(maximum(2,4))
#     print(maximum(-1,-4))

# def palindrome(x):
#     if x > 0:
#         y = str(x)
#         if y[:] == y[::-1]:
#             return True
#         else:
#             return False
#     else:
#         return False
# if __name__ == "__main__":
#     print(palindrome(-121))
#     print(palindrome(123))
#     print(palindrome(111))
    

# def sum_of_list(a):
#     n = int(input('Enter the no.of elements:'))
#     l = []
#     for i in range(n):
#         y =int(input('Enter the elements:'))
#         l.append(y)
#     print(l)
#     s = 0
#     for j in l:
#         s = s + j
#     print(s)
# if __name__ == "__main__":
#     sum_of_list((8,2,3,0,7))
        
        

# def number_checks(a):
#     if a in range(1,100):
#         print(a,'is between the range')
#     else:
#         print(a,'is outside of the range')
# if __name__ == "__main__":
#     number_checks(12)
#     number_checks(123)


# s = lambda x: x+15
# a = s(2)
# # print(a)
# s2 = lambda a, y: a*y
# print(s2(a,2))



# def unknown_num(x):
#     for a in range(2,6):
#         print('Double of number:',a*x)
#         # print('Triple of number:',a*x)
#         # print('Quadrapule of number:',a*x)
#         # print('Quintuple of number:',a*x)
# if __name__ == "__main__":
#     unknown_num(15)
    
    

# def unknown(x):
#     a = int(input('Enter the number:'))
#     c = 15
#     b = 0
#     for i in range(2,a):
#         b+=c
#         print(b)
# if __name__ == "__main__":
#     unknown(15)
        
        
# def unknown(x):
#     print('Double of number of 15 =',x*2)
#     print('Triple of number of 15 =',x*3)
#     print('Quadrapule of number of 15 =',x*4)
#     print('Quintuple of number of 15 =',x*5)
# if __name__ == "__main__":
#     unknown(15)
    
    
#functional
#positional -> based on the position
# def test(c,b,a):
#     print(a)
#     print(b)
#     print(c)
# test(100,101,102)

#default argument -> formal parameters with values and default argument must be last position
# def Test_customers(cid = 112,cname = 'chihni'):
#     print(cid)
#     print(cname)
#     # print(address)
#     # print(ph)
# Test_customers('849','newyork')

# def add(a,b,c =10):
#     pass
#     # print(a+b+c)
# print(add(1,2))

#keyword arguments -> actual parameters with values

# def num(a,b):
#     print(a)
#     print(b)
#     # print(c)
#     # print(d)
# num(a =3,b =4)


#variable length argument   -> * followed by var_name -> tuple format
# def test(*a):
#     s = 0
#     for x in a:
#         s +=x
#     print(s)
# test()
# print()
# test(10)
# print()
# test(10,20)
# print()
# test(10,20,30)

# def test(*a):
#     for x in a:
#         print(x)
# test('sd','asd')
# test('sef',[1,2,3])


#keyword variable length argument -> **followed by var_name -> dict format

def di1(**a):
    print(a)
di1(fsd=123)