#(Reverse Linked List - LC 206)
class ListNode:
    def __init__(self,val,next=None):
        self.val=val
        self.next=next
def reverse_list(head):
        if head is None or head.next is None:
            return head

        new_head=reverse_list(head.next)

        head.next.next=head
        head.next=None

        return new_head 


# --- Testing in VS Code ---
# List banate hain: 1 -> 2 -> 3 -> None
head = ListNode(1, ListNode(2, ListNode(3)))

reversed_head = reverse_list(head)

# Print karke check karte hain: 3 -> 2 -> 1 -> None
curr = reversed_head
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next
print("None")          
        