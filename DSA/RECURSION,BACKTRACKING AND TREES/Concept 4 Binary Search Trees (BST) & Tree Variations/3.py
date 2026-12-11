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

def kth_smallest(root,k):
    count=0
    ans=None
    
    def inorder (node):
        nonlocal count,ans
        if not node or ans is not None:
            return

        inorder(node.left,)

        count+=1
        if k==count:
            ans=node.val
            return

        inorder(node.right,)
    inorder(root)
    return ans  

def lowest_common_ancestor_bst(node, p_val, q_val):
    if not node:
        return
    if p_val< node.val and q_val < node.val:
       return lowest_common_ancestor_bst (node.left,p_val,q_val)  
    if p_val> node.val and q_val > node.val:
        return lowest_common_ancestor_bst(node.right,p_val,q_val)

    return node
# --- Test Cases ---
print("LC 230 (3rd Smallest):", kth_smallest(root, 3))                  # Output: 4 (Order: 0, 2, 4...)
lca_1 = lowest_common_ancestor_bst(root, 2, 8)
print("LC 235 LCA (2 & 8):", lca_1.val if lca_1 else None)            # Output: 6 (Split at root)
lca_2 = lowest_common_ancestor_bst(root, 0, 4)
print("LC 235 LCA (0 & 4):", lca_2.val if lca_2 else None)            # Output: 2 (Both < 6, split at 2)
