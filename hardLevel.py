# Test Case 5: Palindrome (1 Line Only)
def is_palindrome(text): return text == text[::-1]

print(is_palindrome("racecar"))
print(is_palindrome("python"))
print(is_palindrome("habibah"))


# Test Case 6: Armstrong Number
def is_armstrong(num): return num == sum(int(d)**len(str(num)) for d in str(num))

print(is_armstrong(153))
print(is_armstrong(370))
print(is_armstrong(123))
