def add_matrices(a, b):
  row_a, col_a = len(a), len(a[0])
  row_b, col_b = len(b), len(b[0])


  result = [
      [a[i][j] + b[i][j] for j in range(col_a)]
      for i in range(row_a)
  ]

  return result


matrix1 = [[1, 2, 3], [4, 5, 6]]

matrix2 = [[7, 8, 9], [10, 11, 12]]

result = add_matrices(matrix1, matrix2)
print("Matrix Addition Result:")
for row in result:
    print(row)