# LC 23 - Merge k Sorted Lists: k sorted linked lists ko size-k Min-Heap aur (val, i, node) tie-breaker trick se
#  1 sorted list mein merge karna hai.
import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    min_heap = []

    for i, node in enumerate(lists):
        if node:
         
         heapq.heappush(min_heap, (node.val, i, node))

    dummy = ListNode(0)
    tail = dummy

    while min_heap:
        val, i, node = heapq.heappop(min_heap)
        tail.next = node
        tail = tail.next

        if node.next:
            heapq.heappush(min_heap, (node.next.val, i, node.next))

    return dummy.next


# --- Helper functions sirf local testing ke liye ---
def build_list(arr):
    dummy = ListNode(0)
    curr = dummy
    for x in arr:
        curr.next = ListNode(x)
        curr = curr.next
    return dummy.next


def to_array(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# --- Local Testing ---
if __name__ == "__main__":
    sample = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]
    merged = merge_k_lists(sample)
    print(to_array(merged))    # Output: [1, 1, 2, 3, 4, 4, 5, 6]

    print(to_array(merge_k_lists([])))              # Output: []
    print(to_array(merge_k_lists([None])))          # Output: []

# --- Time & Space Complexity (LC 23) ---
# Time:  O(N log k) [N = total nodes across all lists; har node 1 baar push + 1 baar pop hota hai on max size-k heap]
# Space: O(k)       [min_heap mein kisi bhi waqt peak max k nodes hi store hote hain (output links in-place reuse hote hain)]
