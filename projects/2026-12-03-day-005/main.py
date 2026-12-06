"""Daily Python course project."""

import random


#Project 5 - Password Generator

def practice():
    #List of numbers
    numbers = [1, 12, 3, 14, 5]
    
    # shuffle the list of numbers
    random.shuffle(numbers)

    print(f"Numbers: {numbers}")

    print (f"Max 1: {max(numbers)}") # conventional way to find the max number in a list

    max_number = numbers[0] # set the first number as the max number   
    for number in numbers:
        max_number = max(max_number, number) # if the number is greater than the max number, set it as the new max number

    print(f"Max2 : {max_number}")
    
    max_number = 0
    for n in range(len(numbers)):
        if numbers[n] > max_number:
            max_number = numbers[n]

    print(f"Max3 : {max_number}")


    # sum of the first 100 numbers
    total = 0
    highest_number = 100
    for n in range (1, highest_number + 1):
        total += n
    print(f"Sum of first 100 numbers: {total}")

    sum_version2 = sum(range(1, highest_number + 1))
    print(f"Sum of first 100 numbers (version 2): {sum_version2}")

    sum_version3 = (highest_number * (highest_number + 1)) // 2

    print(f"Sum of first 100 numbers (version 3): {sum_version3}")


def project():
    # Store the lowercase letters available for the password.
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
               'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    # Store digits as strings so they can be combined with other characters.
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    # Store the symbols available for the password.
    symbols = ['!', '#', '$', '%', '&', '*']

    # Display a welcome message.
    print("Welcome to the PyPassword Generator!")
    # Ask for a letter count; int() converts the entered text to a whole number.
    nr_letters = int(input("How many letters would you like in your password?\n"))
    # Ask for a symbol count; \n moves the input cursor to the next line.
    nr_symbols = int(input(f"How many symbols would you like?\n"))
    # Ask for a digit count and convert the answer to a whole number.
    nr_numbers = int(input(f"How many numbers would you like?\n"))

    # Create an empty list to collect the chosen characters.
    password_list = []

    # Repeat once for each requested letter; char is an unused loop counter.
    for char in range(nr_letters):
        # Choose a random letter and append it to the list.
        password_list.append(random.choice(letters))

    # Repeat once for each requested symbol.
    for char in range(nr_symbols):
        # Choose a symbol; += adds its characters to the list (one here).
        password_list += random.choice(symbols)

    # Repeat once for each requested digit.
    for char in range(nr_numbers):
        # Choose a digit string and add its single character to the list.
        password_list += random.choice(numbers)

    # Display the characters before mixing their order.
    print(password_list)
    # Rearrange the existing list randomly; shuffle() changes it in place.
    random.shuffle(password_list)
    # Display the characters after shuffling.
    print(password_list)

    # Start with an empty string to build the final password.
    password = ""
    # Visit each character in the shuffled list.
    for char in password_list:
        # Add the current character to the end of the password string.
        password += char

    # Insert the finished password into the message using an f-string.
    print(f"Your password is: {password}")

def main():
    print("Ready for today's Python project!")

    practice()
    project()



if __name__ == "__main__":
    main()
