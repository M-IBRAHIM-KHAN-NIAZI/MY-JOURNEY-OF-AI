# LC 973 - K Closest Points to Origin: Size-k Max-Heap (-dist) rakh kar origin (0, 0) ke sabse qareeb k points return karna hai.
import heapq


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    max_heap = []

    for x, y in points:
        dist = x * x + y * y                       # sqrt() ki zaroorat nahi, sirf comparison kafi hai
        heapq.heappush(max_heap, (-dist, x, y))    # Max-Heap trick: -dist ke sath point store karo

        if len(max_heap) > k:                      # Size k+1 hote hi sabse door wala point bahar nikalo
            heapq.heappop(max_heap)                # Top-k closest points andar safe rahenge

    return [[x, y] for (_, x, y) in max_heap]      # Sirf [x, y] coordinates extract karke return karo
# --- Tuple Length & Unpacking Notes (LC 973) ---

# 1. len(max_heap) Rule (Tuple = 1 single item/box):
#    - Python ki len() list ke andar rakhe TUPLES ginti hai, unke andar ke numbers nahi
#    - e.g., max_heap = [(-18, 3, 3)]                  -> len = 1  (3 nahi!)
#    - e.g., max_heap = [(-26, 5, -1), (-18, 3, 3)]    -> len = 2
#    - Isi liye gatekeeper 'len(max_heap) > 2' sirf 3rd tuple aane par True hota hai

# 2. Tuple Unpacking & List Comprehension: [[x, y] for (_, x, y) in max_heap]
#    - Step 1 (Right side pehle): for (_, x, y) in max_heap -> har tuple (-dist, x, y) ko kholta hai
#    - '_' (underscore) = throwaway variable (matlab -dist hume nahi chahiye, ignore kar do)
#    - Step 2 (Left side baad mein): sirf [x, y] utha kar nayi list mein save karta hai
#    - e.g., [(-20, -2, 4), (-18, 3, 3)] -> Output: [[-2, 4], [3, 3]]


# --- Local Testing ---
if __name__ == "__main__":
    print(k_closest([[1, 3], [-2, 2]], 1))                # Output: [[-2, 2]]
    print(k_closest([[3, 3], [5, -1], [-2, 4]], 2))       # Output: [[-2, 4], [3, 3]]
    print(k_closest([[0, 1], [1, 0]], 2))                 # Output: [[0, 1], [1, 0]]

# --- Time & Space Complexity (LC 973) ---
# Time:  O(n log k) [n points par loop * har push/pop sirf max k+1 size ke heap par O(log k)]
# Space: O(k)       [max_heap mein kisi bhi waqt peak max k+1 tuples hi store hote hain]
