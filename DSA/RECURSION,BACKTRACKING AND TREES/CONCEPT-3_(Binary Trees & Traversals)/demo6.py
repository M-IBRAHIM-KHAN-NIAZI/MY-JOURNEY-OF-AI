# Problem #5 (Main): LeetCode 236 - Lowest Common Ancestor of a Binary Tree (Subtree Signal Match)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample Tree banate hain:
#         1
#        / \
#       2   3
#      / \
#     4   5
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

def lowest_common_ancestor(node, p, q):
    # Base Case 1: Khali hawa (None) mili -> kuch nahi mila (None return)
    # Base Case 2: Target p ya q khud mil gaya -> foran usi node ko upar return karo!
    if not node or node == p or node == q:
        return node

    # 1. Left aur Right subtrees mein targets dhoondho (Postorder Dive)
    left_res = lowest_common_ancestor(node.left, p, q)
    right_res = lowest_common_ancestor(node.right, p, q)

    # 2. Agar dono sides se signal mila -> current node hi LCA hai!
    if left_res and right_res:
        return node

    # 3. Warna jis ek side se signal aaya hai, wahi upar bhej do (ya dono None hon toh None)
    return left_res if left_res else right_res

# --- Test Cases ---
p1, q1 = root.left.left, root.left.right   # Node 4 aur Node 5
p2, q2 = root.left.left, root.right        # Node 4 aur Node 3
p3, q3 = root.left, root.left.right        # Node 2 aur Node 5 (p khud ancestor hai)

print("LC 236 LCA (4, 5):", lowest_common_ancestor(root, p1, q1).val)  # Output: 2
print("LC 236 LCA (4, 3):", lowest_common_ancestor(root, p2, q2).val)  # Output: 1
print("LC 236 LCA (2, 5):", lowest_common_ancestor(root, p3, q3).val)  # Output: 2