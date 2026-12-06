# Matrix Multiplication without using numpy

r1 = int(input("Enter the number of rows of matrix 1: "))
c1 = int(input("Enter the number of columns of matrix 2: "))

r2 = int(input("Enter the number of rows of matrix 2: "))
c2 = int(input("Enter the number of columns of matrix 2: "))

if c1 != r2:
    print("Matrix multiplication not possible")
else:
    print("Enter the elements of matrix A: ")
    A: list = []
    for i in range(r1):
        row: list = []
        for j in range(c1):
            val = int(input())
            row.append(val)
        A.append(row)
    
    print("Enter the elements of matrix B: ")
    B: list = []
    for i in range(r2):
        row: list = []
        for j in range(c2):
            val = int(input())
            row.append(val)
        B.append(row)
    
    C: list = []
    for i in range(r1):
        row: list = []
        for j in range(c2):
            row.append(0)
        C.append(row)

    print("Resultant matrix: ")
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                C[i][j] += A[i][k] * B[k][j]

    for row in C:
        print(row)
