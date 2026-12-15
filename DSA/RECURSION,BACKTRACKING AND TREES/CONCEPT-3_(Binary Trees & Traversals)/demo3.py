#(Path Sum - LC 112)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# the main difference between leetcode 39 and 112 of combination sum is one is list and other is linked list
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
    # Base Case 1 (Dead-End Guard): Agar khali hawa (None) mil jaye toh False
    
    if not node:
        return False

    # Base Case 2 (Leaf Node Check): Agar aakhri dabbe (Leaf) par pahunch gaye
    # toh check karo ke kya bacha hua targetSum exact is node ki value ke barabar hai?
    if not node.left and not node.right:
        return targetSum == node.val  #when we write return something specially when in equality if it match it returns
    #  true otherwise false

    # Top-Down Subtraction (Combination Sum wala 'rem' logic):
    # Current node ki value minus karke bacha hua target neeche bachon ko pass karo
    rem = targetSum - node.val

    # Left ya Right kisi bhi ek raaste se True mil jaye toh answer True hoga
    return has_path_sum(node.left, rem) or has_path_sum(node.right, rem)

# --- Test Cases ---
print("Target 8 (1 -> 2 -> 5):", has_path_sum(root, 8))   # Output: True
print("Target 7 (1 -> 2 -> 4):", has_path_sum(root, 7))   # Output: True
print("Target 4 (1 -> 3)     :", has_path_sum(root, 4))   # Output: True
print("Target 10 (No path)   :", has_path_sum(root, 10))  # Output: False