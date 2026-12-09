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
    max_diameter = 0  # Global record jo ab tak ka sabse bada diameter yaad rakhega

    def height(node):
        nonlocal max_diameter # NONLOCAL RULE: 'max_diameter' is andar wale function ka local variable nahi, 
        #balke bahar wale function mein pada hai.
#Saari recursive child calls mil kar isi ek outer variable ko '=' se update karti hain (bina nonlocal ke UnboundLocalError 
# aayega).
#Note: Bahar padi list mein .append() karne ke liye nonlocal nahi chahiye, lekin number ko '=' se reassign karne ke liye
#  zaroori hai.

        # Base Case: Khali hawa (None) ki height 0 hoti hai
        if not node:
            return 0

        # 1. Left aur Right subtrees se unki height maango (Downward Dive)
        left_h = height(node.left)
        right_h = height(node.right)

        # 2. Is node par banne wale raaste (edges) ko check karo aur record update karo
        max_diameter = max(max_diameter, left_h + right_h)

        # 3. Parent ko upar sirf apni lambi side ki height return karo (LC 104 formula)
        return 1 + max(left_h, right_h)

    height(root)
    return max_diameter

print("LC 543 Diameter (Edges):", diameter_of_binary_tree(root))
# Output: 3