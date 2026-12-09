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

def lowest_common_ancestor(node,p,q):
    if not node or node==p or node==q :
        return node          #none khud ek node ha jo ham init mein banate hn
    left=lowest_common_ancestor(node.left,p,q)
    right=lowest_common_ancestor(node.right,p,q)

    if left and right :
        return node
    return left if left else right

p1, q1 = root.left.left, root.left.right   # Node 4 aur Node 5
p2, q2 = root.left.left, root.right        # Node 4 aur Node 3
p3, q3 = root.left, root.left.right        # Node 2 aur Node 5 (p khud ancestor hai)

print("LC 236 LCA (4, 5):", lowest_common_ancestor(root, p1, q1).val)  # Output: 2
print("LC 236 LCA (4, 3):", lowest_common_ancestor(root, p2, q2).val)  # Output: 1
print("LC 236 LCA (2, 5):", lowest_common_ancestor(root, p3, q3).val)  # Output: 2
