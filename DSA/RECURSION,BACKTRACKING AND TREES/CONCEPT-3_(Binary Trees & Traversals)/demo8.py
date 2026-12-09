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
    # Global record ko -infinity par rakhte hain taake all-negative trees bhi sahi handle hon
    max_sum = float("-inf")
# FLOAT("-INF") RULE: Infinity do taraf hoti hai—float("inf") sabse bada number, aur float("-inf") duniya ka sabse chota
#  (deepest negative) number.
# Faida: Agar max_sum = 0 rakhte aur tree mein sirf negative nodes hote (e.g. [-3]), toh max(0, -3) galti se 0 de deta.
# -inf se shuru karne par tree ka koi bhi negative number record ko tod kar sahi answer deta hai.
    def max_gain(node):
        nonlocal max_sum

        # Base Case: Khali hawa (None) se 0 gain milta hai
        if not node:
            return 0

        # 1. Left aur Right bachon se unka best gain maango
        # Negative Clamp: Agar kisi side se negative sum aaye, toh max(0, ...) se usay 0 kar do (ignore)
        left_gain = max(0, max_gain(node.left))
        right_gain = max(0, max_gain(node.right))

        # 2. Global Record Update (V-Shape Path):
        # Current node ko peak/bridge bana kar Left + Node + Right ka total sum check karo
        current_path_sum = node.val + left_gain + right_gain
        max_sum = max(max_sum, current_path_sum)

        # 3. Parent Ko Return (Single Branch):
        # Parent raasta aage badhane ke liye sirf EK (badi) side le sakta hai, dono nahi!
        # SINGLE-BRANCH RETURN: Parent ko sirf EK badi side (max) return karni hai, dono nahi.
# Dono sides sirf upar 'max_sum' (V-shape) mein jud sakti hain; upar jaate waqt raasta Y-shape mein nahi phat sakta.
        return node.val + max(left_gain, right_gain)

    max_gain(root)
    return max_sum

print("LC 124 Max Path Sum:", max_path_sum(root))
# Output: 42 (Path: 15 -> 20 -> 7)