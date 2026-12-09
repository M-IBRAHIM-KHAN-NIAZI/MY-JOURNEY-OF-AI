# Problem #4 (Main): LeetCode 543 - Diameter of Binary Tree (Nonlocal Max Edges + Height)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample Tree banate hain (Diameter = 3 edges: 4 -> 2 -> 1 -> 3 ya 5 -> 2 -> 1 -> 3):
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

def diameter_of_binary_tree(root):
    max_diameter=0

    def height(node):
        nonlocal max_diameter
        if not node:
            return 0

        left_h=height(node.left)
        right_h=height(node.right)

        max_diameter=max(max_diameter,left_h+right_h)

        return 1+max(left_h,right_h)

    height(root)
    return max_diameter
print(diameter_of_binary_tree(root))

    