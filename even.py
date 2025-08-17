text = "There are 10 apples in 5 different baskets."

even = []

for value in text:
    print(value)  # Prints each character
    if value.isdigit():  # Check if the character is a digit
        num = int(value)  # Convert to integer
        if num % 2 == 0:  # Check if even
            if value not in even:
                even.append(value)

print("even:", even)
