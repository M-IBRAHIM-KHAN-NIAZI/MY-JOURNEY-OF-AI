#(Binary Tree Maximum Path Sum - LC 124)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Sample Tree banate hain (LeetCode Example 2 -> Output: 42):
#        -10
#        /  \
#       9    20
#           /  \
#          15   7
root = TreeNode(-10)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

def max_path_sum(root):
    max_sum=float("-inf")

    def max_gain(node):
        nonlocal max_sum
        if not node:
            return 0

        left_gain=max(0, max_gain(node.left))
        right_gain=max(0, max_gain(node.right))

        current_path_sum=node.val + left_gain + right_gain
        max_sum=max(max_sum,current_path_sum)

        return node.val + max(left_gain,right_gain)
    max_gain(root)
    return max_sum
print(max_path_sum(root))