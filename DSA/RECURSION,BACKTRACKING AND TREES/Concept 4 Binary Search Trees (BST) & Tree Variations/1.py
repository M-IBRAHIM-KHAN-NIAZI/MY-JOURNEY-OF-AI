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

def search_bst(node,val):
    if not node or node.val==val:
        return node
    if val< node.val:
        return  search_bst(node.left,val)
    return search_bst(node.right,val)
# RETURN + RECURSION RULE (Relay Race):
# 1. Neeche jaate waqt: Pehle search_bst(...) call chalta hai aur current room PAUSE ho kar neeche se jawab ka
#  intezar karta hai.
# 2. Wapas aate waqt: Jab neeche se target node (ya None) mil kar wapas aata hai, tab saath wala 'return' chalta hai 
# aur us value ko seedha upar parent ko forward kar deta hai.
def insert_into_bst(node,val):
    if not node:
        return TreeNode(val)
    if val < node.val :
        node.left=insert_into_bst(node.left,val)
    else:
        node.right=insert_into_bst(node.right,val)  

    return node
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

