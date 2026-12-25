class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Use a separate set for rows, columns and squares
        #We use square numbering as illustrated below to find a square index 
        #  ____________
        # | 0 | 1 | 2 |
        # |___|___|___|
        # | 3 | 4 | 5 |
        # |___|___|___|
        # | 6 | 7 | 8 |
        # |___|___|___|

        rows = [{} for _ in range(9)]
        columns = [{} for _ in range(9)]
        squares = [{} for _ in range(9)]
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == ".":
                    continue 
                
                square_index = (r//3)*3 + c//3 #Look at illustration above
                if num in rows[r]:
                    return False
                elif num in columns[c]:
                    return False
                elif num in squares[square_index]:
                    return False
                
                rows[r][num]=1
                columns[c][num]=1
                squares[square_index][num]=1
        return True




