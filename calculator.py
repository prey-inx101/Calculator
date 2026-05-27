def user_menu(): 
    j, a = user_input_number()
    
    while True:
        print("\nMENU")
        print("1) Addition")
        print("2) Subtraction")
        print("3) Multiplication (using repeated addition)")
        print("4) Integer Division (using repeated subtraction)")
        print("5) Exponentiation (using repeated multiplication)")
        print("0) Exit")

        list_options = [0, 1, 2, 3, 4, 5]
        
        try:
            user_input = int(input("Please select from the Options above (0-5): "))
            
            if not user_input in list_options:
                print("Please select from options above and enter the corresponding number (0-5).")
                continue

            if user_input == 0:
                break

            if user_input == 1:
                fxn_addition(j, a)
            elif user_input == 2:
                fxn_subtraction(j, a)
            elif user_input == 3:
                fxn_multiplication_repeated(j, a)
            elif user_input == 4:
                fxn_division_repeated(j, a)
            elif user_input == 5:
                fxn_exponentiation_repeated(j, a)
                
        except ValueError:
            print("Please enter a valid number.")




def user_input_number():
    while True:
        try:
            j = int(input("Please enter first positive integer: "))
            a = int(input("Please enter second positive integer: "))
            if j <= 0 or a <= 0:
                print("Please enter positive integers only.")
                continue
            return j, a
        except ValueError:
            print("Please enter valid positive integers.")



def fxn_addition(j, a):
    result = j + a 
    print ("The sum of", j, "and", a, "is", result)

def fxn_subtraction(j, a):
    result = j - a
    print ("The difference of", j, "and", a, "is", result)

def fxn_multiplication_repeated(j, a):
    result = 0
    for _ in range(a):
        result = result + j
    print ("The product of", j, "and", a, "is", result)



def fxn_division_repeated(j, a):
    if a == 0:
        print("Undefined - cannot divide by zero")
        return
    
    quotient = 0
    remainder = j
    
    while remainder >= a:
        remainder = remainder - a
        quotient = quotient + 1
    
    print("The integer division of", j, "by", a, "is", quotient, "with remainder", remainder)

def fxn_exponentiation_repeated(j, a):
    result = 1
    for k in range(a):
        temp = 0
        for _ in range(result):
            temp = temp + j
        result = temp
    print(j, "raised to", a, "is", result)

user_menu()

