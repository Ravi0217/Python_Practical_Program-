matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Upper Triangular Matrix:")

for i in range(3):
    for j in range(3):
        if i <= j:
            print(matrix[i][j], end=" ")
        else:
            print(0, end=" ")
    print()