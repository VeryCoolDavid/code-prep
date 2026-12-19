class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cols = set()
        negdiag = set() #(r-c) remains the same when we move in negative diagonal
        posdiag = set() #(r+c) remains the same when we move in positive diagonal
        board = [['.'] * n for _ in range(n)]

        def backtrack(r):
            if r == n:
                copy_board = ["".join(row) for row in board] 
                res.append(copy_board)
                return
            for c in range(n):
                if c in cols or (r-c) in negdiag or (r+c) in posdiag:
                    continue
                
                cols.add(c)
                negdiag.add(r-c)
                posdiag.add(r+c)
                board[r][c] = 'Q'
                
                backtrack(r+1)

                cols.remove(c)
                negdiag.remove(r-c)
                posdiag.remove(r+c)
                board[r][c] = '.'
        backtrack(0)
        return res