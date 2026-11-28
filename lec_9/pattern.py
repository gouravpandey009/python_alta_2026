# right angle triangle

# outer loop
# hold row numbers

# for row in range(1 , 6):

#     for col in range(1 , row + 1):
#          print("*" , end = " ")


#     print()


# inverted right angle triangle

# for row in range(5 , 0 , -1):
#     for col in range(row):
#         print("*" , end = "")

#     print()

# number triangle

# for row in range(1 , 6):
#     for number in range(1 , row + 1):
#         print(number , end = " ")
#     print()


# continous number triange

# for row in range(1 , 6):
#     for col in range(row):
#         print(row , end = " ")
#     print()
       
# inverted number triangle

# for row in range(5 , 0 , -1):
#     for number in range(1 , row + 1):
#         print(number , end  = " ")
#     print()
    

# right aligned triangle

# for row in range(1 , 6):
#     # print spaces before the stars
#     for space in range(6 - row):
#         print(" " , end = "")
#     # print star to the current row
#     for star in range(row):
#         print("*" , end = "")
#     print()

# right hollow triangle

# n = 5

# for row in range (1 , n + 1):
#     for col in range(1 , row + 1):
#         if col == 1 or col == row or row == n:
#             print("*" , end = "")
#         else:
#             print(" " , end = "")

#     print()


# print a - e in right angle triangle

# for row in range(1 ,6):
#     for col in range(row):
#         letter = chr(65 + col)
#         print(letter , end = "")
#     print()


# floyd right angle triangle

# number = 1

# for row in range( 1, 6):
#     for col in range(row):
#         print(number , end = " ")
#         number = number + 1
#     print()

# binary right angle triangle

for row in range(1 , 7):
    for col in range(1 , row + 1):
        if(row + col) % 2 == 0:
            print(1 , end =  " ")
        else:
            print(0 , end = " ")
    print()
