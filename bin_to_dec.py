def main():
    print(f"Welcome to the Binary to Decimal Converter")
    
    while True: 
        binary_number = input("Enter a binary number: ") 

        # Handle invalid input.
        if not validate_binary(binary_number):                            
            print("Error: Please enter a valid binary number.") 
            continue

        # call the Convert funcition and display the result   
        decimal_number = convert_binary_to_decimal(binary_number)
        print(f"Decimal number: {decimal_number}")

        # continue choice
        while True: 
            continue_choice  = input("Do you want to convert another binary number? (Y/N): ").lower()
            if continue_choice == "y": 
                break
            elif continue_choice == "n": 
                print("Thank you for using Binary to Decimal Converter")
                return       
            else:
                print("Error: please enter Y or N.")
 
def validate_binary(binary_number): 
    for bit in binary_number:
        if bit != "0" and bit != "1": # Return False if an invalid character is found.
            return False
    return True 

# Convert a binary number to its decimal equivalent. 
def convert_binary_to_decimal(binary_number): 
    decimal_number = 0  # Initialize the decimal result.
    power = 0   # Start with the first power of 2.
    for bit in binary_number[::-1]: # Process the binary number from right to left.
        if bit == "1": 
            decimal_number += 2 ** power # Add the value of each bit set to 1.
        power += 1 # move to the next power of 2.
    return decimal_number

# Start the program.
main()