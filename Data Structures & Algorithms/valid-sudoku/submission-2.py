class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # validate rows
        for i in range(9):
            seen = set()
            for j in range(9):
                item = board[i][j]
                if item in seen:
                    return False
                if board[i][j] != ".":
                    seen.add(item)

        # validate colums
        for i in range(9):
            seen = set()
            for j in range(9):
                item = board[j][i]
                if item in seen:
                    return False
                if item != ".":
                    seen.add(item)

        # validate boxes
        roots = ((0,0),(0,3),(0,6),
                (3,0),(3,3),(3,6),
                (6,0),(6,3),(6,6))
        
        for i,j in roots:
            seen = set()
            for x in range (i, i+3):
                for y in range(j,j+3):
                    item = board[x][y]
                    if item in seen:
                        return False
                    if item != ".":
                        seen.add(item)
        return True