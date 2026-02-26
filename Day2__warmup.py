#Armstrong Number
n = int(input("Enter a number: "))

original = n
power = len(str(n))   
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** power
    n = n // 10

if total == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
    
#print all divisors of a number
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if n % i == 0:
        print(i)
        

#Fizzbuzz
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)