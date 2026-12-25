# LC 1046 - Last Stone Weight: Har turn 2 sabse bhari pathar takra kar end mein bache hue pathar ka weight return karna hai.
import heapq


def last_stone_weight(stones: list[int]) -> int:
    # Max-Heap trick: sab weights ko negative kar do
    heap = [-s for s in stones]
    heapq.heapify(heap)

    while len(heap) > 1:
        first = -heapq.heappop(heap)      # Sabse bhari pathar (wapas positive)
        second = -heapq.heappop(heap)     # Doosra sabse bhari pathar (wapas positive)

        if first != second:
            heapq.heappush(heap, -(first - second))  # Bacha tukda negative karke wapas daalo

    return -heap[0] if heap else 0


# --- Local Testing ---
if __name__ == "__main__":
    stones_1 = [2, 7, 4, 1, 8, 1]
    print(last_stone_weight(stones_1))  # Output: 1

    stones_2 = [5, 5]
    print(last_stone_weight(stones_2))  # Output: 0

    stones_3 = [9]
    print(last_stone_weight(stones_3))  # Output: 9

# --- Time & Space Complexity (LC 1046) ---
# Time:  O(n log n) [negate O(n) + heapify O(n) + while loop ~n turns * push/pop O(log n)]
# Space: O(n)       [heap = [-s for s in stones] ne n size ki nayi list banayi]
    
