class Solution:
    @staticmethod
    def isValid(arr):
        nums = set()
        for number in arr:
            if number != ".":
                if number in nums:
                    print(number, "already in", nums)
                    return False
                nums.add(number)
        return True
    
    def validRow(self, board, row):
        row = board[row]
        return self.isValid(row)
        
    def validColumn(self, board, column):
        col = [row[column] for row in board]
        return self.isValid(col)
    
    def validSquare(self, board, row, col):
        numbers = []
        for i in range(row, row+3):
            numbers.extend(board[i][col:col+3])
        return self.isValid(numbers)
    
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        valid = True
        for i in range(9):
            valid = valid and self.validRow(board, i) and self.validColumn(board, i)
            if not valid:
                return False
        
        for i in range(0, 9, 3):
            print("validating sqaure")
            for j in range(0, 9, 3):
                valid = valid and self.validSquare(board, i, j)
                if not valid:
                    return False
        return True