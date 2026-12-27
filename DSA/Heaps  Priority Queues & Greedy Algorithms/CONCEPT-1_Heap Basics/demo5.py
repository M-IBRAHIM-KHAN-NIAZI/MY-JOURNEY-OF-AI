# LC 347 - Top K Frequent Elements: Hash Map se frequency count karke size-k Min-Heap ke zariye k sabse frequent numbers return karna hai.
import heapq


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1          # Har number ki frequency count karo
                     
    min_heap = []
    for num, freq in count.items():
        heapq.heappush(min_heap, (freq, num))       # we put freq first cuz python sorted or imply rules according to first thing in heapq
        #freq pehle rakha taake min frequency index 0 par rahe

        if len(min_heap) > k:                       # Size k+1 hote hi sabse kam frequency wala bahar nikalo
            heapq.heappop(min_heap)

    return [num for (_, num) in min_heap]           # freq ignore (_) karke sirf numbers return karo


# --- Local Testing ---
if __name__ == "__main__":       # order matter nahi karta
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))    # Output: [2, 1]
    print(top_k_frequent([1], 1))                   # Output: [1]
    print(top_k_frequent([4, 1, -1, 2, -1, 2, 3], 2))  # Output: [-1, 2]

###      IMP INFO      ### 
#count[num] → key mili toh value do, warna crash (KeyError)
#count.get(num) → key mili toh value do, warna None
#count.get(num, 0) → key mili toh value do, warna 0 (backup)

# for k in count: → sirf key (num)
# for v in count.values(): → sirf value (freq)
# for k, v in count.items(): → dono ek saath (num, freq) tuple ki shakal mein return kare ga 

# --- Time & Space Complexity (LC 347) ---
# Time:  O(n log k) [count loop O(n) + unique items 'm' par heap push/pop O(m log k); worst case m=n -> O(n log k)]
# Space: O(n + k)   [count dictionary mein max n unique keys + min_heap mein peak max k+1 tuples] -> simplified O(n)
