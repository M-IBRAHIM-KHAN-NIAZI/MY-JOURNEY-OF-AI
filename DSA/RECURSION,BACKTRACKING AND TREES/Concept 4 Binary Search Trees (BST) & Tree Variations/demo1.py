# (Search & Insert in a BST - LC 700 & LC 701)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample BST banate hain:
#         4
#        / \
#       2   7
#      / \
#     1   3
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

# --- 1A: LeetCode 700 (Search in a BST) ---
def search_bst(node, val):
    # Base Case 1: Khali hawa (None) mili -> target tree mein nahi hai
    # Base Case 2: Target mil gaya (node.val == val) -> yahi node return karo
    if not node or node.val == val:
        return node

    # BST Rule: Target chota hai toh sirf Left jao (Right ko poora skip!)
    if val < node.val:
        return search_bst(node.left, val)

    # Target bada hai toh sirf Right jao (Left ko poora skip!)
    return search_bst(node.right, val)

# --- 1B: LeetCode 701 (Insert into a BST) ---
def insert_into_bst(node, val):
    # Base Case: Khali jagah (None) mil gayi -> naya dabba bana kar parent ko return karo
    if not node:
        return TreeNode(val)

    # BST Rule: Agar nayi value choti hai toh Left mein insert karke node.left update karo
    if val < node.val:
        node.left = insert_into_bst(node.left, val)
    # Agar nayi value badi hai toh Right mein insert karke node.right update karo
    else:
        node.right = insert_into_bst(node.right, val)

    # Current node ko wapas upar parent se joda rakho
    return node

# Helper: Inorder Traversal (BST mein hamesha Sorted Output deta hai!)
def inorder_print(node):
    if not node:
        return []
    return inorder_print(node.left) + [node.val] + inorder_print(node.right)

# --- Test Cases ---
found = search_bst(root, 2)
print("LC 700 Search (2):", found.val if found else None)         # Output: 2
            
print("Before Insert (Sorted):", inorder_print(root))              # [1, 2, 3, 4, 7]
root = insert_into_bst(root, 5)
print("After Insert 5 (Sorted):", inorder_print(root))             # [1, 2, 3, 4, 5, 7]