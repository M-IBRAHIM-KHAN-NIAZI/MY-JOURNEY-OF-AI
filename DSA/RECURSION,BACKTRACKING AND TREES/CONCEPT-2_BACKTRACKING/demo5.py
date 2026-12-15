# LEETCODE 22 : GENERATE PARENTHESES
n = 2
result = []

def backtrack(open_count, close_count, path):
    # Base Case: Jab n open aur n close brackets lag jayein (total length = 2 * n)
    if len(path) == 2 * n:
        result.append("".join(path))  # List ['(', ')'] ko string '()' bana kar save karta hai
        return

    # Choice 1: Agar abhi open brackets bache hain toh '(' lagao
    if open_count < n:
        path.append("(")
        backtrack(open_count + 1, close_count, path)
        path.pop()

    # Choice 2: Agar close brackets open se kam hain tabhi ')' lagao (Pruning Guard)
    if close_count < open_count:
        path.append(")")
        backtrack(open_count, close_count + 1, path)
        path.pop()

backtrack(0, 0, [])
print(result)