"""
2024
"""


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for row in board:
            if not self.is_valid(row):
                return False

        # check cols
        for col_idx in range(len(board)):
            col = [row[col_idx] for row in board]
            if not self.is_valid(col):
                return False

        # check boxes
        for i in range(0, 9, 3):  # Iterate over rows of 3
            for j in range(0, 9, 3):  # Iterate over columns of 3
                box = []
                for k in range(3):  # Traverse each 3x3 box
                    for l in range(3):
                        box.append(board[i + k][j + l])
                if not self.is_valid(box):
                    return False
        return True

    # sudoku validator functions
    def is_valid(self, lst: List[str]) -> bool:
        if self.has_duplicate(lst):
            return False

        for elm in lst:
            if elm == ".":
                continue
            if not self.is_valid_number(int(elm)):
                return False

        return True

    # helper methods
    def has_duplicate(self, lst: List[str]) -> bool:
        visited = set()
        for elm in lst:
            if elm in visited:
                return True
            else:
                if elm != ".":
                    visited.add(elm)

        return False

    def is_valid_number(self, num: int) -> bool:
        return num >= 1 and num <= 9
