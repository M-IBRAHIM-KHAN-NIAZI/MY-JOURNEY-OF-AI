# Problem #5 (Bonus): LeetCode 226 - Invert Binary Tree (In-Place Pointer Swap)
#Part 1: Problem Kya Hai? (Tree Ko Sheeshe Mein Ulta Karna)
#Is problem mein humein tree ka root diya jata hai aur humein poora tree left-to-right mirror flip (invert) karke wapas
# return karna hota hai. Yani har node ka jo Left bacha tha woh Right ban jaye, aur jo Right bacha tha woh Left ban jaye.

#Original Tree                 Inverted Tree (Mirror)
 #          1                                 1
#         /   \                             /   \
 #       2     3           ===>            3     2
  #     / \   / \                         / \   / \
   #   4   5 6   7                       7   6 5   4


def invert_tree(node):
    if not node:
        return 

    # Left aur Right bachon ko aapas mein swap karo (Mirror Flip)
    node.left, node.right = node.right, node.left

    # Yahi swap neeche Left aur Right subtrees par bhi chalao
    invert_tree(node.left)
    invert_tree(node.right)

    return node # it means we are returning head (1) so the new swapping trees will be return