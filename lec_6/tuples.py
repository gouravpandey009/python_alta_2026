# ============================================================
# TUPLES: A beginner-friendly introduction
# ============================================================
# A tuple stores multiple values in one variable. It keeps items
# in order, and its items cannot be changed after it is created.


# 1. Create a tuple and access its items
# ------------------------------------------------------------
student = ("Aman", 101, "CSE", 85)

print("Student record:", student)

# Indexes start at 0: 0 is the first item, 1 is the second, and so on.
print("Name:", student[0])
print("Roll number:", student[1])
print("Branch:", student[2])
print("Marks:", student[3])

# Negative indexes count backward from the end of the tuple.
print("Last item:", student[-1])
print("Second-last item:", student[-2])


# 2. Create a tuple with one item
# ------------------------------------------------------------
# The comma makes this a tuple: (10) is an int, but (10,) is a tuple.
single_value = (10,)
print("\nSingle-item tuple:", single_value)
print("Type:", type(single_value))


# 3. Unpack a tuple into variables
# ------------------------------------------------------------
# Each variable receives the item at the same position.
name, roll_no, branch, marks = student

print("\nUnpacked name:", name)
print("Unpacked roll number:", roll_no)
print("Unpacked branch:", branch)
print("Unpacked marks:", marks)

# The number of variables must match the number of tuple items.
# This raises ValueError: student has 4 items, but only 3 variables.
# name, roll_no, marks = student


# 4. Use tuple values in a calculation
# ------------------------------------------------------------
# This tuple contains a student's name followed by four subject marks.
result = ("Riya", 91, 85, 88, 96)
name, mark_1, mark_2, mark_3, mark_4 = result

total = mark_1 + mark_2 + mark_3 + mark_4
maximum_marks = 400  # Four subjects, each out of 100.
percentage = (total / maximum_marks) * 100

print("\nStudent:", name)
print("Marks:", mark_1, mark_2, mark_3, mark_4)
print("Total marks:", total)
print("Percentage:", percentage)


# 5. Tuples are immutable
# ------------------------------------------------------------
marks_tuple = (78, 85, 92)
print("\nOriginal tuple:", marks_tuple)

# Uncomment this line to see a TypeError: tuple items cannot be changed.
# marks_tuple[0] = 95

# You can assign a new tuple to the same variable.
marks_tuple = (95, 85, 92)
print("New tuple:", marks_tuple)

# Lists are mutable, so their items can be changed.
marks_list = [78, 85, 92]
marks_list[0] = 95
print("Updated list:", marks_list)


# 6. Find a tuple's length and join tuples
# ------------------------------------------------------------
data = (10, 20, 30)
print("\nNumber of items:", len(data))

# The + operator joins tuples and creates a new tuple.
first_pair = (10, 20)
second_pair = (30, 40)
combined = first_pair + second_pair
print("Combined tuple:", combined)



