##LC 79 : WORD SEARCH
board = [
    ["A", "B"],
    ["C", "D"]
]
word = "ABD"
rows=len(board)
columns=len(board[0])

def backtrack(r,c,k):
    if  k==len(word):
        return True

    if r<0 or r>=rows or c<0 or c>=columns or board[r][c]!=word[k]:
        return False
    temp=board[r][c]
    board[r][c]= "#"


    found=(
        backtrack(r+1,c,k+1) or
        backtrack(r-1,c,k+1) or
        backtrack(r,c+1,k+1) or
        backtrack(r,c-1,k+1)
    )
    board[r][c]=temp
    return found
def exist():
    for r in range(rows):
        for c in range(columns):
            if backtrack(r,c,0):

              return True
            return False
print(exist())    

