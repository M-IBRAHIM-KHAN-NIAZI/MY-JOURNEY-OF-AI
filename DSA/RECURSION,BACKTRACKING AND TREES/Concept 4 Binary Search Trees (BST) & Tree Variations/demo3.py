# Problem #3: LeetCode 230 (Kth Smallest in BST) & LeetCode 235 (Lowest Common Ancestor of a BST)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample BST banate hain:
#         6
#        / \
#       2   8
#      / \
#     0   4
root = TreeNode(6)
root.left = TreeNode(2, TreeNode(0), TreeNode(4))
root.right = TreeNode(8)

# --- 3A: LeetCode 230 (Kth Smallest Element in a BST) ---
def kth_smallest(root, k):
    count = 0
    ans = None

    def inorder(node):
        nonlocal count, ans
        # Base Case + Early Exit: Agar leaf ke neeche gaye ya answer mil chuka hai toh ruk jao
        if not node or ans is not None:
            return

        # 1. Pehle sabse chote numbers (Left) par jao
        inorder(node.left)

        # 2. Current node ko gino (Sorted order mein visit ho raha hai)
        count += 1
        if count == k:
            ans = node.val
            return

        # 3. Phir bade numbers (Right) par jao
        inorder(node.right)

    inorder(root)
    return ans

# --- 3B: LeetCode 235 (Lowest Common Ancestor of a BST) ---
def lowest_common_ancestor_bst(node, p_val, q_val):
    if not node:
        return None

    # Agar dono targets chote hain -> LCA Left side mein hai
    if p_val < node.val and q_val < node.val:
        return lowest_common_ancestor_bst(node.left, p_val, q_val)

    # Agar dono targets bade hain -> LCA Right side mein hai
    if p_val > node.val and q_val > node.val:
        return lowest_common_ancestor_bst(node.right, p_val, q_val)

    # Split Point: Ek Left mein aur ek Right mein (ya khud node == p/q) -> Yahi LCA hai!
    return node

# --- Test Cases ---
print("LC 230 (3rd Smallest):", kth_smallest(root, 3))                  # Output: 4 (Order: 0, 2, 4...)
lca_1 = lowest_common_ancestor_bst(root, 2, 8)
print("LC 235 LCA (2 & 8):", lca_1.val if lca_1 else None)            # Output: 6 (Split at root)
lca_2 = lowest_common_ancestor_bst(root, 0, 4)
print("LC 235 LCA (0 & 4):", lca_2.val if lca_2 else None)            # Output: 2 (Both < 6, split at 2)