# program to add two matrices using nested loops

X = [[12,7,3],
     [4 ,5,6],
        [7 ,8,9]]
Y = [[5,8,1],
        [6,7,3],
        [4,5,9]]
Z = [[0,0,0],
        [0,0,0],
        [0,0,0]]

# iterate through rows
for i in range(len(X)):
   # iterate through columns
   for j in range(len(X[0])):
       Z[i][j] = X[i][j] + Y[i][j]
for row in Z:
   print(row)