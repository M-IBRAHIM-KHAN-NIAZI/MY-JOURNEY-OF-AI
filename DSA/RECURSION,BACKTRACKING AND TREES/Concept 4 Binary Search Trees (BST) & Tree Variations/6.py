class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def sorted_array_to_bst(nums):
    def build (left,right):
        if left>right :
            return

        mid=(left +right)//2

        node=TreeNode(nums[mid])

        node.left=build(left,mid-1)

        node.right=build(mid+1,right)

        return node
    return build(0,len(nums)-1)

# --- Test Case (Inorder traversal check karne ke liye) ---
def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

nums = [-10, -3, 0, 5, 9]
balanced_root = sorted_array_to_bst(nums)

print("Root Value:", balanced_root.val)             # Output: 0 (Beech wala!)
print("Inorder Check:", inorder(balanced_root))     # Output: [-10, -3, 0, 5, 9]
