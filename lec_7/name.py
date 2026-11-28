name = input("Enter your full name")
# remove space
clean_name = name.strip()
# lower case
normalize_name = clean_name.lower()

print(normalize_name)

print(len(normalize_name))

if normalize_name:
    print(normalize_name[0])
    print(normalize_name[-1])
else:
    print("Name cannot be empty")