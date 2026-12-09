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
        if not node:
            return 0 
        left_h=check_height(node.left)
        if left_h==-1 :
            return -1

        right_h=check_height(node.right)
        if right_h==-1 :
            return -1

        if abs(left_h-right_h)> 1:
            return -1

        return 1+ max(left_h,right_h)
    return check_height(root)!=-1
print("Example 1 (Balanced)  :", is_balanced(balanced_root))    # Output: True
print("Example 2 (Unbalanced):", is_balanced(unbalanced_root))  # Output: False
        