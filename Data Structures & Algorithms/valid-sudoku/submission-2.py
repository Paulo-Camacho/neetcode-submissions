class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # what i want { 1 : {1..9}, 2 : { 1...9}}
        # somehow i need to define what box i am inside of
        boxes = defaultdict(set)
        rows = defaultdict(set)
        columns = defaultdict(set)
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                box_key = (r//3, c//3)
                if value == ".":
                    continue
                if value in boxes[box_key]:
                    return False
                if value in rows[r]:
                    return False
                if value in columns[c]:
                    return False
                columns[c].add(value)
                boxes[box_key].add(value)
                rows[r].add(value)
            

        return True
