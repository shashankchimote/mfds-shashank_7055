def sub_matrix(matrix, row, col):
  return [
      [matrix[r][c] for c in range(len(matrix)) if c != col]
      for r in range(len(matrix))
      if r != row
  ]


def determinant(matrix):
  n = len(matrix)

  if n == 1:
    return matrix[0][0]

  if n == 2:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

  det = 0

  for j in range(n):
    
    submatrix = sub_matrix(matrix, 0, j)
    det += ((-1) ** j ) * matrix[0][j] * determinant(submatrix)

  return det



matrix = [[1, 2, 3 ,9], [0, 4, 5, 4], [1, 0, 8, 5], [3, 4, 5, 0]]

result = determinant(matrix)
print(f"The determinant is {result}")