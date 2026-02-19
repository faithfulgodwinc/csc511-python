#python program to create the muyltiplication table from 1 to 10 of a number

#take input from user   
num = int(input("Display multiplication of? "))

#use for loop to iterate 10 times
for i in range(1, 11):
    print(num, 'x', i, '=', num * i)

