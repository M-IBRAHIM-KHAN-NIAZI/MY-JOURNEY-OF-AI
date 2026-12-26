# LC 215 - Kth Largest Element in an Array: Unsorted list mein se size-k Min-Heap rakh kar kth sabse bada element return karna hai.
import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)    # Har number ko heap mein daalo (Sift-Up)

        if len(min_heap) > k:            # Size k+1 hote hi sabse chhota bahar nikalo
            heapq.heappop(min_heap)      # Top-k bade elements andar safe rahenge

    return min_heap[0]                   # Top-k mein sabse chhota = exact kth largest


# --- Local Testing ---
if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))           # Output: 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # Output: 4
    print(find_kth_largest([10], 1))                         # Output: 10

# --- Time & Space Complexity (LC 215) ---
# Time:  O(n log k) [n elements par loop * har push/pop sirf max k+1 size ke heap par O(log k)]
# Space: O(k)       [min_heap mein kisi bhi waqt sirf k elements store hote hain]
