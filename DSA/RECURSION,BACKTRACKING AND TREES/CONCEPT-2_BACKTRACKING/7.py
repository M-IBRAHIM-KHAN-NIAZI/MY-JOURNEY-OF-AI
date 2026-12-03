##leetcode 51 : N QUEENS
n=4
result=[]

cols=set()
pos_diagonal=set()
neg_diagonal=set()

board=[["."]*n for _ in range(n)]
#print(board)
def backtrack(r):
    if r==n :
  # --- Long Way (Zyada lines wala tareeqa - commented) ---
        # copy = []
        # for row in board:
        #     copy.append("".join(row))

        # --- Short Way (1-line List Comprehension - active) ---      
        copy=["".join(row)for row in board]
        result.append(copy)
        return
    for c in range(n):
        if c in cols or (r+c) in pos_diagonal or (r-c) in neg_diagonal:
            continue
        cols.add(c)
        pos_diagonal.add(r+c)
        neg_diagonal.add(r-c)
        board[r][c]="Q"

        backtrack(r+1)

        cols.remove(c)
        pos_diagonal.remove(r+c)
        neg_diagonal.remove(r-c)
        board[r][c]="."
backtrack(0)
print(result)        






