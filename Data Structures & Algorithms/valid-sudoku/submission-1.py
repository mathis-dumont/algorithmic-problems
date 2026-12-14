class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])

        valid = ['.', '1', '2', '3', '4', '5', '6', '7', '8', '9']

        seen = []
        for r in range(rows):
            for c in range(cols):
                if board[r][c] not in valid or board[r][c] in seen:
                    return False
                elif board[r][c] != '.':
                    seen.append(board[r][c])
            seen = []

        for c in range(cols):
            for r in range(rows):
                if board[r][c] not in valid or board[r][c] in seen:
                    return False
                elif board[r][c] != '.':
                    seen.append(board[r][c])
            seen = []

        for i in range(3):
            for j in range(3):
                for r in range(3):
                    for c in range(3):
                        board[3*i+r][3*j+c]
                        if board[3*i+r][3*j+c] not in valid or board[3*i+r][3*j+c] in seen:
                            return False
                        elif board[3*i+r][3*j+c] != '.':
                            seen.append(board[3*i+r][3*j+c])
                seen = []
        return True



                