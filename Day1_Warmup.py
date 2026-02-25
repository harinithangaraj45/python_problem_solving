#Prime Number
n = int(input("Enter a number: "))

if n <= 1:
    print("Not Prime")
else:
    i = 2
    is_prime = True

    while i < n:
        if n % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime:
        print("Prime")
    else:
        print("Not Prime")
        
#Reverse a number
n = int(input("Enter a number: "))

rev = 0

while n > 0:
    last_digit = n % 10
    rev = rev * 10 + last_digit
    n = n // 10

print("Reversed number:", rev)

#check palindrome or not
n = int(input("Enter a number: "))

original = n
rev = 0

while n > 0:
    last_digit = n % 10
    rev = rev * 10 + last_digit
    n = n // 10

if original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
    
#Sum of digits
n = int(input("Enter a number: "))

total = 0

while n > 0:
    last_digit = n % 10
    total = total + last_digit
    n = n // 10

print("Sum of digits:", total)

#count digits
n = int(input("Enter a number: "))

count = 0

# Special case for 0
if n == 0:
    count = 1
else:
    while n > 0:
        n = n // 10
        count += 1

print("Number of digits:", count)