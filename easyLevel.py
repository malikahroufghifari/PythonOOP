#Test Case 1: Check Even or Odd(1 Line Only)
def check_even_odd(num): 
    return "Even" if num % 2 == 0 else "Odd"

print("The number is", check_even_odd(4))
print("The number is", check_even_odd(7))

#Test Case 2: Check Positive or Negative or Zero
def check_number(num): 
    return "Positive" if num > 0 else "Negative" if num < 0 else "Zero"

print("The number is", check_number(10))
print("The number is", check_number(-5))
print("The number is", check_number(0))
