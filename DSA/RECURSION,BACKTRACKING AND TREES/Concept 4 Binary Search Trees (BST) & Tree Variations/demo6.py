# Concept 4 Bonus: LeetCode 108 - Convert Sorted Array to Binary Search Tree

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def sorted_array_to_bst(nums):
    # Helper function jo array ke 'left' se 'right' index tak tree banayega
    def build(left, right):
        # Base Case: Jab left pointer right se aage nikal jaye toh hissa khali hai
        if left > right:
            return None

        # 1. Bilkul beech wala index nikalo
        mid = (left + right) // 2

        # 2. Beech wale number ka Root node banao
        node = TreeNode(nums[mid])

        # 3. Left half (left se mid - 1) se Left Subtree banao
        node.left = build(left, mid - 1)

        # 4. Right half (mid + 1 se right) se Right Subtree banao
        node.right = build(mid + 1, right)

        return node # head return karde gy

    return build(0, len(nums) - 1)

# --- Test Case (Inorder traversal check karne ke liye) ---
def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

nums = [-10, -3, 0, 5, 9]
balanced_root = sorted_array_to_bst(nums)

print("Root Value:", balanced_root.val)             # Output: 0 (Beech wala!)
print("Inorder Check:", inorder(balanced_root))     # Output: [-10, -3, 0, 5, 9]