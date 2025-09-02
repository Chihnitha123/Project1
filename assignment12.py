# for i in range(1,11):
#     print(end='')
#     for j in range(1,11):
#             print(i,'X',j,'=',i*j)
#     print()
# for i in range(1,11):
#     for j in range(1,11):

#             print(j,'X',i,'=',j*i,end=' ')
            
#             # print(f"{j} X {i} = {i*j}    ",end = ' ')
#     print()
# print()

# number = int(input('Enter the number:'))
# if number >0:
#     p1 = 1
#     for i in range(1,number+1):
#         p1 *= i
#     print('Factorial of number:',p1)
# else:
#     print('No factorial')
# print()

# for i in range(1,6):
#     for j in range(1,6):
#         print(j)
#     print()

for i in range(3):
    # print('@')
    for j in range(3):
        print('*',end = ' ')
    print()
print()


# my_string = "hello world"
# str2 = ''
# for i in my_string:    # i -> h e l l o   w o r l d
#     str2= i +str2      # h - h + ''
# print(str2)            # he- e+ h


# l1 = 0
# l2 = 1
# print(l1)
# print(l2)
# for i in range(12):
#     sum = l1 +l2
#     l1 =l2
#     l2 = sum
#     print(sum)
# print()

# l1 = 0
# l2 = 1
# l3 = []
# l3.append(l1)
# l3.append(l2)
# for x in range(15):
#     sum = l1+l2
#     l1 = l2
#     l2 = sum
#     l3.append(sum)
# print(l3)
# print()


# for i in range(1,6):
#     #print(i)
#     for j in range(1,i+1):
        
#         print(i,end = ' ')
#     print()
# print()

#armstrong number
# 153 -> 1 cube + 5 cube + 3 cube = 153
# num1 = input('Enter the number:')
# # cube = i **3
# sum = 0
# for i in num1:
#     integer = int(i)
#     cube = integer **3
#     sum += cube
# str_sum = str(sum)       # num2 = int(num1)
# if num1 == str_sum:      # num2 == sum
#     print(num1,":It is a Armstrong number")
# else:
#     print(num1,"It is not a Armstrong number")  
# print()


num1 = input('Enter the number:')
num2 = int(num1)
if num2 > 0:
    length = len(num1)
    sum = 0
    for i in num1:
        integer = int(i)
        cube = integer **length
        sum += cube
    if num2 == sum:      # num2 == sum
        print(num2,":It is a Armstrong number")
        
    else:
        print(num2,"It is not a Armstrong number")  

else:
    print('Enter the correct number')
    
