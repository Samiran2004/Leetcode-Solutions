class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        row = len(matrix)
        col = len(matrix[0])

        for j in range(col):

            max_val = matrix[0][j]

            for i in range(row):
                if matrix[i][j] > max_val:
                    max_val = matrix[i][j]
            
            for i in range(row):
                if matrix[i][j] == -1:
                    matrix[i][j] = max_val
        
        return matrix