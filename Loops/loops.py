
#LIST

# list = [10,20,30,40,50,60,70,80,90,100]
# sum = 0
# for i in list:
#     sum = sum + i
#     sum = sum/len(list)
# print("AVG is :", round(sum))

#TABLE PROGRAM
# ===============================

# n= int(input("enter a num :" ))
# 
# for i in range(1,11):
#     mul = n * i
#     print(i, "*", n, "=", mul)
# =================================================
# Nested for loop

# companies = ["google","Apple","HCl", "rane"]
#
# for i in companies:
#     print("we will print each letter of the company-", i)
#     for j in i:
#         print(j,end= " ")

# =========================================================

#WHILE LOOP

# x=0
# while True:
#     x+=1
#     if not(x % 4 and x % 7):
#         break
# print(x,"is divisible by 4 and 7")

#WHILE LOOP ----GUESSING GAME


# import random
# n = random.randint(1,100)
# print(n)
# guess = int(input("enter integer between 1 to 100 :"))
#
# while guess != n:
#     if guess < n:
#         print("your guess is low")
#         guess = int(input("enter integer between 1 to 100 : "))
#     elif guess > n:
#         print("your guess is high ")
#         guess = int(input("enter integer between 1 to 100 :"))
#     else:
#         print("your guess wass correct")
#         break
#     print()

# ===================================================================

#NESTED LOOP


row = 7
for i in range(1,row+1):
    for j in range(1, i+1):
        print("#", end=" ")
    print()