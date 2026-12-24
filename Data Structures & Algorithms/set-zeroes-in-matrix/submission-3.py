class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        couples = []
        ROWS, COLS =  len(matrix), len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0: 
                    couples.append((r, c))

        for r, c in couples:
            for i in range(COLS): 
                if matrix[r][i] != 0:
                    matrix[r][i] = 0
            for i in range(ROWS):
                if matrix[i][c] != 0: 
                    matrix[i][c] = 0 

        

