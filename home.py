



def password_length():
    while True:
        try:
            print("===================================================================")
            print("The password must be at least 8 and at most 70 characters long.\n")
            size = int(input("Enter the desired password length: "))
            if size < 0 or size < 8:
                   print("\nSize not allowed. Enter an integer greater than or equal to 8.")    
                   continue
            if size >=8 or size <=70:
                break # Generate password later
        except ValueError: 
            print("This is not a valid integer. Try again.")
        
        
password_length()
