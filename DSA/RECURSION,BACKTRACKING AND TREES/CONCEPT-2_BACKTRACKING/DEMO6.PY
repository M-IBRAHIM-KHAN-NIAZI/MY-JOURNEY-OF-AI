##LC 79 : WORD SEARCH
board = [
    ["A", "B"],
    ["C", "D"]
]
word = "ABD"

rows = len(board)
cols = len(board[0])

def backtrack(r, c, k):
    # Base Case 1 (Manzil): Saare letters match ho gaye!
    if k == len(word):
        return True

    # Pruning Guard (Deewar): Grid se bahar nikle, ya letter match nahi hua
    if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[k]:
        return False

    # 1. Choose: Current cell ko '#' bana do taake is raste mein dobara use na ho
    temp = board[r][c]
    board[r][c] = "#"

    # 2. Explore: Chaaron directions (Down, Up, Right, Left) check karo
    found = (#if anyone condion met this will give us TRUE otherwise FALSE
        backtrack(r + 1, c, k + 1) or
        backtrack(r - 1, c, k + 1) or
        backtrack(r, c + 1, k + 1) or
        backtrack(r, c - 1, k + 1)
        )
    

    # 3. Unchoose: Wapas aate waqt cell ka asli letter restore kar do
    board[r][c] = temp
    return found

# Grid ke har cell se start karke check karo
def exist():
    for r in range(rows):
       for c in range(cols):
        if backtrack(r, c, 0):
            return True
        return False
            

print(exist())