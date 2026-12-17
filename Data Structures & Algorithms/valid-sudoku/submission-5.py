class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        from what i remember is that column, row, and boxes need to be unique
        """

        # some = { 1: { }}
        # this will hold a tuple to suggest a unique box value
        boxes = defaultdict(set)
        columns = defaultdict(set)
        # i am getting stuck on how to keep unique column values
        for y in range(9):
            rows = set()
            for x in range(9):
                r_key, c_key = y//3,x//3
                value = board[x][y]
                if value == ".":
                    continue
                if value in rows:
                    print("1", value)
                    return False
                if value in columns[x]:
                    print("2")
                    return False
                if value in boxes[(r_key,c_key)]:
                    print("3")
                    return False
                rows.add(value)
                columns[x].add(value)
                boxes[(r_key,c_key)].add(value)
        # print(boxes)
        return True

                






