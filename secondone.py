# python program to check if the input is prime or not

# num = 407

#take input from user
num = int(input("Enter a num ber: "))

# prime numbers are greater than 1
if num > 1:
   # check for factors
   for i in range(2, num):
       if (num % i) == 0:
           print(num, "is not a prime number")
           print(i, "times", num//i, "is", num)
           break
   else:
       print(num, "is a prime number")