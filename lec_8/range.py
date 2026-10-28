
# Python range() examples
# The range() function creates a sequence of numbers.
# It is often used with loops.

# Generate numbers from 0 to 4

for number in range(5):
    print(number)


for number in range(5):
    print(number)
    for number in range(2, 7):
        print(number)
    for number in range(2, 11, 2):
        print(number)
    for number in range(2, 11, 2):
        print(number)


# Generate even numbers in a user-defined range

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Move to the first even number if start is odd
if start % 2 != 0:
    start = start + 1

# Add 2 each time to generate even numbers
for number in range(start, end + 1, 2):
    print(number)


start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))


if start % 2 != 0:
    start = start + 1

for number in range(start, end + 1, 2):
    print(number)


# Generate the first few multiples of a number

number = int(input("Enter a number: "))
count = int(input("How many multiples do you want? "))

# Start from the first multiple and increase by number
for i in range(1, count + 1):
    multiple = number * i
    print(multiple)




# Print numbers in reverse order

for number in range(10, 0, -1):
    print(number)



# Generate odd numbers in a user-defined range

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# If start is even, move to the next number
if start % 2 == 0:
    start = start + 1

# Increase by 2 to generate only odd numbers
for number in range(start, end + 1, 2):
    print(number)



# Print numbers divisible by the given divisor

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
divisor = int(input("Enter the divisor: "))

# Check each number in the given range
for number in range(start, end + 1):
    # A remainder of zero means exact divisibility
    if number % divisor == 0:
        print(number)




# Print even numbers in descending order

end = int(input("Enter an even ending number: "))

# Start at the given number and subtract 2 each time
for number in range(end, 1, -2):
    print(number)


for i in range(2, 8, 2):
    print(i)

for i in range(5, 0, -2):
    print(i)

for i in range(3):
    print("Python")



for i in range(1, 6):
    print(i)



# Number Series Explorer

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

print("Ascending sequence:")

# Print numbers from start to end, including end
for number in range(start, end + 1):
    print(number)

print("Even numbers:")

# Check each number and print only even numbers
for number in range(start, end + 1):
    if number % 2 == 0:
        print(number)

multiple_number = int(input("Enter a number for multiples: "))

print("First five multiples:")

# Generate five multiples of the given number
for i in range(1, 6):
    print(multiple_number * i)

print("Reverse sequence:")

# Print the sequence from end to start
for number in range(end, start - 1, -1):
    print(number)


