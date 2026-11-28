# name = "  gOUrAv "
# print(name)

# name = "Gourav Pandey"
# print(name)
# print(len(name))

# text = "GOURAV"

# print(text[0])
# print(text[1])
# print(text[-2])

# string slicing

# MID
# print(text[2:5])

# last three char

# print(text[3:])

# complete string
# print(text[:])



# text = "    Hello Python           "
# print(text.strip())
# print(text.lstrip())
# print(text.rstrip())


# case conversion

# text = "python Programming"
# print(text.upper())
# print(text.lower())
# print(text.capitalize()) that only convert here 1st letter


# replace

# text = "I like python"
# text1 = "I like games"

# new_text = text.replace("python" , "Java")
# new_text1 = text1.replace("games" , "Java")

# print(new_text)
# print(new_text1)

# text cleaner and analyzer

text = input("Enter a sentence")
print(text)

# clean and normalize

clean_text = text.strip()
normalized_text = clean_text.lower()

# after cleaning
character_count = len(clean_text)

# count char after removing all spaces

no_space_count = len(clean_text.replace(" " , ""))



print(clean_text)
print(normalized_text)
print(character_count)
print(no_space_count)





