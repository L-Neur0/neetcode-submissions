class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        rowZero = False 

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0: 
                    matrix[0][c] = 0 

                    if r > 0: 
                        matrix[r][0] = 0
                    else: 
                        rowZero = True

        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[0][c] == 0 or matrix[r][0] == 0: 
                    matrix[r][c] = 0 
        # now we have to handle the first column, if the origin was zero, we need to zero out the column and the row. 
        if matrix[0][0] == 0: 
            for r in range(rows):
                matrix[r][0] = 0 
        # then the second row
        if rowZero: 
            for c in range(cols):
                matrix[0][c] = 0 
