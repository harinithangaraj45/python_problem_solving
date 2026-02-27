#Palindrome of the number
n = int(input("Enter a number: "))

original = n
reverse = 0

if n < 0:
    print("Not Palindrome")
else:
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    if reverse == original:
        print("Palindrome")
    else:
        print("Not Palindrome")
        
n = int(input("Enter how many numbers: "))

a, b = 0, 1


#fibbonic series
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
    
    
  
#factorail of the number  
n = int(input("Enter a number: "))

fact = 1

if n < 0:
    print("Factorial not defined for negative numbers")
else:
    for i in range(1, n + 1):
        fact *= i

    print("Factorial is:", fact)
    
    
