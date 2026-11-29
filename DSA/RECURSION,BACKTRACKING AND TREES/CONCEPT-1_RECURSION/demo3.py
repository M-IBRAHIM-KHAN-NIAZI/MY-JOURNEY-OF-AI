#(Reverse Linked List - LC 206)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverseList(head):
    # Base Case: agar list khali ho ya sirf 1 node bacha ho
    if head is None or head.next is None:
        return head

    # Recursive Step (Downward): baqi list ko reverse karne bhejo
    new_head = reverseList(head.next)

    # Unwinding: agle node ka arrow wapas apni taraf modo
    head.next.next = head
    head.next = None

    return new_head


# --- Testing in VS Code ---
# List banate hain: 1 -> 2 -> 3 -> None
head = ListNode(1, ListNode(2, ListNode(3)))

reversed_head = reverseList(head)

# Print karke check karte hain: 3 -> 2 -> 1 -> None
curr = reversed_head
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next
print("None")