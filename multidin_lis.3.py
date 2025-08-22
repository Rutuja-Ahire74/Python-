

matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]


sum = 0
for i in matrix:
    for j in (i):
        sum = sum + j
print(sum)

#Row Sum

sum = 0

lis = []
for i in matrix:
    for j in i :
        sum = sum + j
    lis.append(sum)
    sum = 0
print(lis)

#colume sum

sum = 0
lis = []
for i in matrix:
    for j in range (i):
         sum += matrix[i][j]
         sum.append(sum)
         sum=0
print(lis)

