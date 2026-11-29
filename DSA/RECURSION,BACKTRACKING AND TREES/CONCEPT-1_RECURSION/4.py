#(Merge Two Sorted Lists - LC 21)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def mergeTwoLists(list1, list2):
    if list1 is None:
        return list2
    if list2 is None:
        return list1

    if list1.val<=list2.val:
        list1.next=mergeTwoLists(list1.next,list2)
        return list1
    else:
        list2.next=mergeTwoLists(list2.next,list1)
        return list2  

# --- Testing in VS Code ---
# List 1: 1 -> 3 -> None
l1 = ListNode(1, ListNode(3))
# List 2: 2 -> 4 -> None
l2 = ListNode(2, ListNode(4))

merged = mergeTwoLists(l1, l2)

# Print karke check karte hain: 1 -> 2 -> 3 -> 4 -> None
curr = merged
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next
print("None")    