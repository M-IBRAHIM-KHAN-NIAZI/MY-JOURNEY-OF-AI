# Problem #4 (Bonus): LeetCode 110 - Balanced Binary Tree (abs() Check + -1 Early-Exit)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# --- Example 1: BALANCED Tree (Output: True) ---
#         1
#        / \
#       2   3
#      / \
#     4   5
balanced_root = TreeNode(1)
balanced_root.left = TreeNode(2)
balanced_root.right = TreeNode(3)
balanced_root.left.left = TreeNode(4)
balanced_root.left.right = TreeNode(5)

# --- Example 2: UNBALANCED Tree (Output: False) ---
#         1
#        / \
#       2   3
#      /
#     4
#    /
#   6       <-- Node 2 par Left height = 2, Right height = 0 (Farq = 2 > 1!)
unbalanced_root = TreeNode(1)
unbalanced_root.left = TreeNode(2)
unbalanced_root.right = TreeNode(3)
unbalanced_root.left.left = TreeNode(4)
unbalanced_root.left.left.left = TreeNode(6)

def is_balanced(root):
    def check_height(node):
        # Base Case: Khali hawa (None) ki height 0 hoti hai
        if not node:
            return 0

        # 1. Pehle Left subtree ki height check karo
        left_h = check_height(node.left)
        if left_h == -1:      # Early-Exit: Agar Left side pehle hi unbalanced hai toh foran -1 upar bhejo!
            return -1

        # 2. Phir Right subtree ki height check karo
        right_h = check_height(node.right)
        if right_h == -1:     # Early-Exit: Agar Right side pehle hi unbalanced hai toh foran -1 upar bhejo!
            return -1

        # 3. Current node par rule check: Left aur Right height ka farq 1 se zyada nahi hona chahiye
        if abs(left_h - right_h) > 1:
#ABS() RULE: abs() ka matlab Absolute Value hai—yeh negative (-) farq ko bhi positive (+) bana deta hai (e.g. abs(-2) = 2).
#Faida: Chahe Left branch lambi ho ya Right branch (0 - 2 = -2 ya 2 - 0 = 2), ek hi line mein dono sides ka farq check ho
#  jata hai.         
            return -1         # Rule toot gaya! Unbalanced signal (-1) return karo

        # 4. Sab theek hai -> parent ko apni normal height return karo (LC 104 formula)
        return 1 + max(left_h, right_h)

    # Agar aakhir mein -1 nahi aaya, toh tree Balanced (True) hai!
    return check_height(root) != -1

print("Example 1 (Balanced)  :", is_balanced(balanced_root))    # Output: True
print("Example 2 (Unbalanced):", is_balanced(unbalanced_root))  # Output: False