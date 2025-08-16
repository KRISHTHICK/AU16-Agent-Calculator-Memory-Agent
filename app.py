class Solution:
    def solveNQueens(self, n: int):
        res = []
        board = ["." * n for _ in range(n)]  # immutable rows; we replace characters when placing/removing

        cols = set()      # columns already used by a queen
        diag1 = set()     # main diagonals (r - c) already used
        diag2 = set()     # anti-diagonals (r + c) already used

        def place_char(s, idx, ch):
            # helper: returns s with s[idx] replaced by ch
            return s[:idx] + ch + s[idx+1:]

        def backtrack(r: int):
            # r = current row to place a queen
            if r == n:
                res.append(board[:])  # found a full valid board
                return

            for c in range(n):
                if c in cols or (r - c) in diag1 or (r + c) in diag2:
                    continue  # (r, c) is attacked; skip

                # choose: place queen at (r, c)
                cols.add(c)
                diag1.add(r - c)
                diag2.add(r + c)
                board[r] = place_char(board[r], c, 'Q')

                # explore next row
                backtrack(r + 1)

                # unchoose: remove queen and restore state
                board[r] = place_char(board[r], c, '.')
                cols.remove(c)
                diag1.remove(r - c)
                diag2.remove(r + c)

        backtrack(0)
        return res
