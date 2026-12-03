##leetcode 51 : N QUEENS
n = 4
result = []

cols = set()       # Kaunse columns mein Queen lag chuki hai
pos_diag = set()   # (r + c) har '/' diagonal par hamesha same rehta hai
neg_diag = set()   # (r - c) har '\' diagonal par hamesha same rehta hai

board = [["."] * n for _ in range(n)]

def backtrack(r):
    # Base Case (Manzil): Saari rows (0 se n-1) mein Queens safe lag gayin!
    if r == n:
     # --- Long Way (Zyada lines wala tareeqa - commented) ---
            # copy = []
            # for row in board:
            #     copy.append("".join(row))
    
            # --- Short Way (1-line List Comprehension - active) ---     
        copy = ["".join(row) for row in board]
        result.append(copy)
        return

    # Current row 'r' ke liye har column 'c' (0 se n-1) check karo
    for c in range(n):
        # Pruning Guard: Kya is column ya dono diagonals mein pehle se Queen hai?
        if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
            continue

        # 1. Choose: Queen rakho aur teeno sets mein lock lagao
        cols.add(c)
        pos_diag.add(r + c)
        neg_diag.add(r - c)
        board[r][c] = "Q"

        # 2. Explore: Agli row (r + 1) par jao (+ PAUSE)
        backtrack(r + 1)

        # 3. Unchoose: Wapas aane par Queen hatao aur teeno sets saaf karo (+ RESUME)
        cols.remove(c)
        pos_diag.remove(r + c)
        neg_diag.remove(r - c)
        board[r][c] = "."

backtrack(0)
print(result)