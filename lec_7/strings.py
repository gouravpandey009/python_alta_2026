# ==========================================================
# STRING OPERATIONS IN PYTHON
# ==========================================================
# This file explains how to work with strings in Python.
# We will learn about:
# 1. String indexing
# 2. String slicing
# 3. String methods like strip(), upper(), lower(), title()
# 4. Replacing text
# 5. Cleaning and analyzing user input
# ==========================================================

# -----------------------------
# BASIC STRING EXAMPLES
# -----------------------------

name = "   aMAN pANDEY   "
print("Original name:", name)

# Store a student's name in a string
student_name = "Gourav Pandey"

# Display the complete name
print("Student Name:", student_name)

# Display the total number of characters
print("Total Characters:", len(student_name))

# Store a sample string
text = "PYTHON"

# Access the first character
print("First character:", text[0])

# Access the third character
print("Third character:", text[2])

# Access the last character
print("Last character:", text[-1])

# Extract characters from index 2 up to index 4
print("Characters from index 2 to 4:", text[2:5])

# Get the first three characters
print("First three characters:", text[:3])

# Get the last three characters
print("Last three characters:", text[3:])

# Get the complete string
print("Complete string:", text[:])

# ==========================================================
# PROGRAM 1: STRING INDEXING AND SLICING
# ==========================================================

# Store a sample string
text = "PYTHON"

# Display the complete string
print("\nOriginal String:", text)

# Count the total number of characters
print("Total Characters:", len(text))

# Access the first character
print("First Character:", text[0])

# Access the third character
print("Third Character:", text[2])

# Access the last character
print("Last Character:", text[-1])

# Extract the first three characters
print("First Three Characters:", text[:3])

# Extract characters from index 2 to index 4
print("Selected Characters:", text[2:5])

# Extract the last three characters
print("Last Three Characters:", text[3:])

# ----------------------------------------------------------
# STRING CLEANING EXAMPLES
# ----------------------------------------------------------

# Store text containing extra spaces
name = "   Aman Pandey   "

# Remove spaces from the beginning and end
clean_name = name.strip()

# Display the cleaned name
print("Cleaned Name:", clean_name)

text = "Python Programming"

# Convert all letters to uppercase
print("Uppercase:", text.upper())

# Convert all letters to lowercase
print("Lowercase:", text.lower())

# Capitalize the first character
print("Capitalized:", text.capitalize())

# Convert each word to title case
print("Title Case:", text.title())

# Replace a word in a sentence
sentence = "I like Java"
new_sentence = sentence.replace("Java", "Python")
print("Replaced sentence:", new_sentence)

# ==========================================================
# PROGRAM 2: STRING METHODS AND TEXT CLEANING
# ==========================================================

# Take a name with possible extra spaces from the user
name = input("Enter your name: ")

# Remove spaces from the beginning and end
clean_name = name.strip()

# Convert the name to title case
formatted_name = clean_name.title()

# Display the original input
print("Original Input:", name)

# Display the cleaned name
print("Cleaned Name:", clean_name)

# Display the formatted name
print("Formatted Name:", formatted_name)

# Display the character count after removing outer spaces
print("Character Count:", len(clean_name))

# Display the name in uppercase
print("Uppercase Name:", clean_name.upper())

# Display the name in lowercase
print("Lowercase Name:", clean_name.lower())

# Take a sentence from the user
text = input("Enter a sentence: ")

# Display the entered sentence
print("Original Text:", text)

# Remove spaces from the beginning and end
clean_text = text.strip()

# Convert the cleaned text to lowercase
normalized_text = clean_text.lower()

print("Cleaned Text:", clean_text)
print("Normalized Text:", normalized_text)

# Count characters after cleaning the text
character_count = len(clean_text)

# Count characters after removing all spaces
no_space_count = len(clean_text.replace(" ", ""))

print("Total Characters:", character_count)
print("Characters Without Spaces:", no_space_count)

# Check that the string is not empty
if clean_text:
    # Display the first character
    print("First Character:", clean_text[0])

    # Display the last character
    print("Last Character:", clean_text[-1])
else:
    print("No text was entered.")

# ==========================================================
# PROGRAM 3: TEXT CLEANER AND ANALYZER
# ==========================================================

# Take text input from the user
text = input("Enter a sentence: ")

# Display the original input
print("\nOriginal Text:", text)

# Remove extra spaces from both ends
clean_text = text.strip()

# Convert the cleaned text to lowercase
normalized_text = clean_text.lower()

# Count all characters, including spaces between words
character_count = len(clean_text)

# Remove ordinary spaces and count the remaining characters
no_space_text = clean_text.replace(" ", "")
no_space_count = len(no_space_text)

# Display cleaned and analyzed text
print("Cleaned Text:", clean_text)
print("Normalized Text:", normalized_text)
print("Total Characters:", character_count)
print("Characters Without Spaces:", no_space_count)

# Access the first and last characters only if text exists
if clean_text:
    print("First Character:", clean_text[0])
    print("Last Character:", clean_text[-1])
else:
    print("No text was entered.")

# ==========================================================
# Q1: NAME CLEANER
# ==========================================================

# Take the full name from the user
name = input("Enter your full name: ")

# Remove spaces from both ends
clean_name = name.strip()

# Convert the name into title case
formatted_name = clean_name.title()

# Display the cleaned and formatted name
print("Cleaned Name:", formatted_name)

# Count the characters in the cleaned name
print("Character Count:", len(clean_name))

# Check whether the name contains any text
if clean_name:
    # Display the first character
    print("First Character:", clean_name[0])

    # Display the last character
    print("Last Character:", clean_name[-1])
else:
    # Handle empty input
    print("Name cannot be empty.")

# ==========================================================
# Q2: SENTENCE ANALYZER
# ==========================================================

# Take a sentence from the user
sentence = input("Enter a sentence: ")

# Remove spaces from the beginning and end
clean_sentence = sentence.strip()

# Convert the sentence to uppercase
upper_text = clean_sentence.upper()

# Convert the sentence to lowercase
lower_text = clean_sentence.lower()

# Count all characters in the cleaned sentence
total_characters = len(clean_sentence)

# Remove ordinary spaces to count non-space characters
text_without_spaces = clean_sentence.replace(" ", "")
characters_without_spaces = len(text_without_spaces)

# Display the analyzed results
print("Cleaned Sentence:", clean_sentence)
print("Uppercase:", upper_text)
print("Lowercase:", lower_text)
print("Total Characters:", total_characters)
print("Characters Without Spaces:", characters_without_spaces)

# Check whether at least five characters are available
if len(clean_sentence) >= 5:
    # Extract the first five characters
    print("First Five Characters:", clean_sentence[:5])
else:
    # Handle sentences shorter than five characters
    print("Sentence contains fewer than five characters.")

# ==========================================================
# Q3: USERNAME GENERATOR
# ==========================================================

# Take the user's full name
full_name = input("Enter your full name: ")

# Remove extra spaces from the beginning and end
clean_name = full_name.strip()

# Convert the name to lowercase
lower_name = clean_name.lower()

# Remove spaces between the words
username_name = lower_name.replace(" ", "")

# Take the user's birth year
birth_year = input("Enter your birth year: ")

# Check whether both inputs contain useful text
if username_name and birth_year.strip():
    # Create the username by combining name and birth year
    username = username_name + birth_year.strip()

    # Display the generated username
    print("Generated Username:", username)

    # Display the length of the username
    print("Username Length:", len(username))
else:
    # Handle empty name or birth year
    print("Name and birth year cannot be empty.")


