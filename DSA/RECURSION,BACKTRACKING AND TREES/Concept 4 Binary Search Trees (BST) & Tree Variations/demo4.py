# Problem #4: LeetCode 450 - Delete Node in a BST (3-Case Surgery + Inorder Successor)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample BST banate hain:
#         5
#        / \
#       3   6
#      / \   \
#     2   4   7
root = TreeNode(5)
root.left = TreeNode(3, TreeNode(2), TreeNode(4))
root.right = TreeNode(6, None, TreeNode(7))

def delete_node(node, key):
    # Base Case: Target tree mein mila hi nahi
    if not node:
        return None

    # --- STAGE 1: Target ko dhoondho aur updated subtree wapas jodo ---
    if key < node.val:
        node.left = delete_node(node.left, key)
    elif key > node.val:
        node.right = delete_node(node.right, key)

    # --- STAGE 2: Target mil gaya (node.val == key) -> 3 Cases ---
    else:
        # Case 1 & Case 2: Agar Left khali hai (0 ya sirf Right child) -> Right bacha upar bhej do
        if not node.left:
            return node.right
        # Case 2: Agar Right khali hai (sirf Left child) -> Left bacha upar bhej do
        if not node.right:
            return node.left

        # Case 3 (Dono Children Mojud): Right subtree ka sabse chota (Inorder Successor) dhoondho
        successor = node.right
        while successor.left:
            successor = successor.left

        # Successor ki value current node mein copy karo
        node.val = successor.val

        # Ab Right subtree mein se us purane successor dabbe ko delete kar do
        node.right = delete_node(node.right, successor.val)

    # Current node (updated connections ke saath) upar parent ko return karo
    return node

# Helper: Tree ko sorted order mein dekhne ke liye
def inorder(node):
    if not node:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)

# --- Test Cases ---
print("Original BST:", inorder(root))            # [2, 3, 4, 5, 6, 7]

root = delete_node(root, 3)                      # Case 3 (2 children: 2 and 4)
print("After Deleting 3:", inorder(root))        # [2, 4, 5, 6, 7]

root = delete_node(root, 6)                      # Case 2 (1 child: 7)
print("After Deleting 6:", inorder(root))        # [2, 4, 5, 7]

root = delete_node(root, 2)                      # Case 1 (Leaf node)
print("After Deleting 2:", inorder(root))        # [4, 5, 7]