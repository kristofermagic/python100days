"""Daily Python course project."""

# Day 2. Data types, Numbers, Operations, Type conversion, f-Strings
# Tip Calculator

def practice():
    """Print a name and its first character to practice string indexing."""

    #Strings
    name = "Michel"
    print(name, "first char: ", name[0])
    print("Last char: ", name[-1])

    print("123" + "456")


    #Integers Whole numbers
    print(5 + 5)

    #Large Integers
    print(123_234_678) # result 123234678 (justo to clarify)

    #Float = Floating Point Number
    print(54.32)

    #Boolean: True/ False
    print(5==4) # print False

    #Type Error, Checking and Conversion
    #Checking the data type using te funcition type()

    list = ["michel", 5, 5.6, True]
    for dt in list:
        print(type(dt))

    # <class 'str'>
    # <class 'int'>
    # <class 'float'>
    # <class 'bool'>

    #Casting values 

    print(int("123"))

    input_name = 12
    name = input_name if isinstance(input_name, str) else "Invalid type"
    if name!="Invalid type":
        print("validaded name!!!!")
    else:
        print("No valid name")

    int_value = 15 if type("5")==int else 0
    print("Integer value: ", int_value)

    #Mathematical operations
    print("Operations + - / : ")
    print("Operations order: PEMDAS: paretheses, exponent, multiplication/division, addition/substraction")
    print("integer conversion auto: 5//3 = ", 5//3)
    print("Exponent: 2 a la 8 = 256 : ", 2**8)

    print(round(3.8)) # 4
    print(round(3.3)) # 3

    #Left assignment +=, -=, /=, *=
    
    count = 0
    count += 1
    print(count)

    #f-String
    age = 45
    print(f"Michel is {age} years old")
    

    

def tipCalculator():
    """Ask for the bill, tip, and group size, then return each person's share."""
    bill = float(input("What was the total bill? :"))
    tip = int(input("How much tips would you like to give: (10, 12, 15)% "))
    count_people = int(input("How many people to split the bill?"))

    total_bill = (bill*tip/100 + bill)/count_people
    total_bill = round(total_bill, 2)

    return total_bill

def exercice():
    """Run the tip calculator and display the amount each person should pay."""
    print("Welcome to the Tip  Python project!")
    
    bill = tipCalculator()
    print(f"Each person should pay: ${bill}")

def main():
    """Run the selected Day 2 practice exercise."""
    
    #practice()
    exercice()
    


if __name__ == "__main__":
    main()
