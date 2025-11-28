# 1. Method to add two numbers
def add_numbers(a, b):
    return a + b






# 2. Method to check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True






# 3. Method to reverse a string
def reverse_string(s):
    return s[::-1]






# 4. Method to calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)






# 5. Method to find the maximum in a list
def find_max(lst):
    return max(lst)





# 6. Method to count vowels in a string
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)





# 7. Method to check if a word is a palindrome
def is_palindrome(word):
    return word == word[::-1]





# 8. Method to calculate Fibonacci sequence up to n terms
def fibonacci(n):
    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]






# 9. Method to sort a list
def sort_list(lst):
    return sorted(lst)





# 10. Method to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

















print(add_numbers(5, 3))            # 8
print(is_prime(17))                 # True
print(reverse_string("hello"))      # "olleh"
print(factorial(5))                 # 120
print(find_max([2, 8, 4]))          # 8
print(count_vowels("Python"))       # 1
print(is_palindrome("madam"))       # True
print(fibonacci(7))                 # [0, 1, 1, 2, 3, 5, 8]
print(sort_list([3, 1, 2]))         # [1, 2, 3]
print(celsius_to_fahrenheit(25))    # 77.0