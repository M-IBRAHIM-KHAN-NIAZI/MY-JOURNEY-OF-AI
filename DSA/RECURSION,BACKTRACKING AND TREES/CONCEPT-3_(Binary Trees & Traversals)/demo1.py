class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Practical Tree banate hain:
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

# 1. LC 144: PREORDER (Node -> Left -> Right)
def preorder(node, res):
    if not node:               # Base Case: Khali hawa (None) mili toh U-turn
        return
    res.append(node.val)       # 1. Pehle NODE
    preorder(node.left, res)   # 2. Phir LEFT
    preorder(node.right, res)  # 3. Phir RIGHT

# 2. LC 94: INORDER (Left -> Node -> Right)
def inorder(node, res):
    if not node:
        return
    inorder(node.left, res)    # 1. Pehle LEFT
    res.append(node.val)       # 2. Beech mein NODE
    inorder(node.right, res)   # 3. Phir RIGHT

# 3. LC 145: POSTORDER (Left -> Right -> Node)
def postorder(node, res):
    if not node:
        return
    postorder(node.left, res)  # 1. Pehle LEFT
    postorder(node.right, res) # 2. Phir RIGHT
    res.append(node.val)       # 3. Sabse aakhir mein NODE

pre_res, in_res, post_res = [], [], []
preorder(root, pre_res)
inorder(root, in_res)
postorder(root, post_res)

print("LC 144 Preorder :", pre_res)   # [1, 2, 4, 5, 3]
print("LC 94  Inorder  :", in_res)    # [4, 2, 5, 1, 3]
print("LC 145 Postorder:", post_res)  # [4, 5, 2, 3, 1]