#(Maximum Depth - LC 104)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample Tree banate hain (Depth = 3):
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

def max_depth(node):
    if not node:
        return 0
    left_height=max_depth(node.left)
    right_height=max_depth(node.right)

    return 1+ max(left_height,right_height)

print(max_depth(root))