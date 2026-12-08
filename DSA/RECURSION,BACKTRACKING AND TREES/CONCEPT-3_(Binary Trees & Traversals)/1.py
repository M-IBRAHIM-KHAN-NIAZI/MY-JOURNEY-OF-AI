# (DFS Traversals - LC 144, 94, 145)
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
 
def preorder(node,res):  #res means result
    if not node:
        return
    res.append(node.val)
    preorder(node.left,res)
    preorder(node.right,res)

def inorder(node,res):
    if not node:
        return
    inorder(node.left,res)
    res.append(node.val)
    inorder(node.right,res)

def postorder(node,res):
    if not node:
        return
    postorder(node.left,res)
    postorder(node.right,res)
    res.append(node.val)

pre_res, in_res, post_res = [], [], []
preorder(root, pre_res)
inorder(root, in_res)
postorder(root, post_res)

print("LC 144 Preorder :", pre_res)   # [1, 2, 4, 5, 3]
print("LC 94  Inorder  :", in_res)    # [4, 2, 5, 1, 3]
print("LC 145 Postorder:", post_res)  # [4, 5, 2, 3, 1]
