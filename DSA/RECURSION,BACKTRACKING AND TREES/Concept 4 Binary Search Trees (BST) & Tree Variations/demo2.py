# Problem #2: LeetCode 98 - Validate Binary Search Tree (Top-Down Range Boundaries)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_valid_bst(root):
    # Helper jo har node ko uski allowed (low, high) boundary ke saath check karega
    def validate(node, low, high):
        # Base Case 1: Khali hawa (None) hamesha valid BST hoti hai
        if not node:
            return True

        # Base Case 2 (Boundary Break): Agar number apni allowed range se bahar gaya -> False!
        if not (low < node.val < high):
            return False

        # Left jao toh upper limit 'node.val' ban gayi, Right jao toh lower limit 'node.val' ban gayi
        # Dono sides ka True hona zaroori hai (is liye 'and' lagaya)
        return (
            validate(node.left, low, node.val) and
            validate(node.right, node.val, high)
        )

    # Root se shuru karo jahan (-inf, +inf) sab kuch allowed hai
    return validate(root, float("-inf"), float("inf"))

# --- Test Case 1: Valid BST ---
#       2
#      / \
#     1   3
valid_root = TreeNode(2, TreeNode(1), TreeNode(3))
print("Test 1 (Valid BST):", is_valid_bst(valid_root))      # Output: True

# --- Test Case 2: Classic Trap Invalid BST ---
#       5
#      / \
#     1   4
#        / \
#       3   6
invalid_root = TreeNode(5)
invalid_root.left = TreeNode(1)
invalid_root.right = TreeNode(4, TreeNode(3), TreeNode(6))
print("Test 2 (Trap BST):", is_valid_bst(invalid_root))   # Output: False