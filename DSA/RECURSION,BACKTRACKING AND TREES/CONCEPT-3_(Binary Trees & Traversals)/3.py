#(Path Sum - LC 112)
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

def has_path_sum(node, targetSum):
    if not node:
        return False
    if not node.left and not node.right:
        return node.val==targetSum

    rem=targetSum-node.val
    return has_path_sum(node.left,rem) or has_path_sum(node.right,rem) 

print("Target 8 (1 -> 2 -> 5):", has_path_sum(root, 8))   # Output: True
print("Target 7 (1 -> 2 -> 4):", has_path_sum(root, 7))   # Output: True
print("Target 4 (1 -> 3)     :", has_path_sum(root, 4))   # Output: True
print("Target 10 (No path)   :", has_path_sum(root, 10))  # Output: False    