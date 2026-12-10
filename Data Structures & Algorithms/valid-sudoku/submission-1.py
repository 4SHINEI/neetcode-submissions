class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def ValidRow(row):
            valid = True
            seen = set()
            for i in range(len(row)):
                if row[i] == ".":
                    continue
                else:
                    if row[i] in seen:
                        valid = False
                    else:
                        seen.add(row[i])
                
            return valid


        def AllValidRows(board):
            valid = True
            for row in board:
                if ValidRow(row) == False:
                    valid = False
            return valid

        def AllValidColumns(board):
            valid = True
            for c in range(9):
                seen = set()
                for r in range(9):
                    cell = board[r][c]
                    if cell == ".":
                        continue
                    elif cell in seen:
                        valid = False
                    else:
                        seen.add(cell)
            return valid
                        

        def AllValidBoxes(board):
            valid = True
            for box_row in range (0, 9, 3):
                for box_column in range(0, 9, 3):
                    seen = set()
                    for r in range(box_row, box_row + 3):
                        for c in range(box_column, box_column + 3):
                            cell = board[r][c]
                            if cell == ".":
                                continue
                            elif cell in seen:
                                valid = False
                            else:
                                seen.add(cell)
            return valid

        
        return AllValidRows(board) and AllValidColumns(board) and AllValidBoxes(board)
               