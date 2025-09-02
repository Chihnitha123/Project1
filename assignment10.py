#1)
# number = int(input('Enter the number:'))
# if number >= 0:
#     print(number,":is a positive number")
# else:
#     print(number,":is a negative number")
# print()

#2)
# num1 = int(input('Enter the number1:'))
# if num1 > 0:
#     print(num1,":It is a positive number")
# elif num1 < 0:
#     print(num1,":It is a negative number") 
# else:
#     print(num1,'It is zero')
# print()

#3)
# year = int(input('Enter the year:')) 
# if year % 4 == 0:
#     print(year,":It is a leap year")
# else:
#     print(year,":It is not a leap year") 
# print()
    
#4)
# score_of_suresh = 55
# if score_of_suresh > 90:
#     print('Suresh got "A Grade"')
# elif score_of_suresh > 80 and score_of_suresh < 90:
#     print('Suresh got "B Grade"')
# elif score_of_suresh > 70 and score_of_suresh < 80:
#     print('Suresh got "C Grade"')
# elif score_of_suresh > 50 and score_of_suresh < 70:
#     print('Suresh got "D Grade"')
# elif score_of_suresh < 35 :
#     print('Suresh got "F Grade"')
# print()

# # #5)
# str1 = eval(input("Enter the str1:"))
# vowels = ['A','E','I','O','U','a','e','i','o','u']
# for char in str1:
#     if char in vowels:              ####all chars in a string
#         print(char,'vowel')
#     else:
#         print(char,'consonant')
# print()

#5)
# str1 = eval(input('Enter the char:'))
# vowels = ['A','E','I','O','U','a','e','i','o','u']
# if len(str1) == 1:                          ### only one char in string
#     if str1 in vowels:
#         print(str1,":It is a vowel")
#     else:
#         print(str1,":It is a consonant")
# else:
#     for char in str1:
#         if char in vowels:                 ###all chars in a string
#             print(char,':It is a vowel')
#         else:
#             print(char,":It is a consonant")
# print()

#5)
# str1 = eval(input("Enter the str1:"))
# vowels = ['A','E','I','O','U','a','e','i','o','u'] 
# str1.split()
# str2 = []
# for char in str1:
#     if char in vowels:
#         a = char
#         str2.append(a)
#     else:
# print()

#6)
# x = eval(input('Enter the color:'))
# ### colors = ['red','green','yellow']
# ### for y in colors:
# if x == 'red':
#     print(x,":Stop")
# elif x == 'green':
#     print(x,":Let's go")
# elif x == 'yellow':
#     print(x,":ready to go")               
# else:
#     print('Enter the correct color')
# print()

# #7)
# num1 = int(input('Enter the number:'))
# # for i in range(26):
# if num1 in range(26):
#     print(num1,":is inside the range")
# else:
#     print(num1,"is outside of the range")
# print()

#8)
# Str = "hello"
# l1 = []
# for char in Str:
#     if char not in l1:
#         l1.append(char)
# print(l1)
# str2 = "world"
# l2 = []
# for i in str2:
#     if i not in l2:
#         l2.append(i)
# print(l2)
# l3 = []
# for a in l1:
#     if a in l2:
#         print(a,end = "")
# print()

#8)
Str = "hello"
str2 = "world"
l1 = [x for x in Str if x]
