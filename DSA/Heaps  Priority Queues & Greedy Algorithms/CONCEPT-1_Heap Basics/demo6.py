# LC 451 - Sort Characters By Frequency: Hash Map se frequency count karke Max-Heap (-freq, char) se descending order mein string banana hai.
import heapq


def frequency_sort(s: str) -> str:
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    max_heap = []
    for ch, freq in count.items():
        heapq.heappush(max_heap, (-freq, ch))

    result = []
    while max_heap:
        neg_freq, ch = heapq.heappop(max_heap)
# --- Tuple Unpacking & Max-Heap Sign Flip Notes (LC 451) ---

# 1. Single variable (item = heappop) vs Unpacking (neg_freq, ch = heappop):
#    - Agar 1 variable rakho: item = (-2, 'e') -> POORA tuple 1 box mein aata hai
#      (phir item[0] aur item[1] alag se nikalna padta hai; item * 2 tuple ko repeat kar dega, string ko nahi)
#    - Agar 2 variables rakho: neg_freq, ch = heapq.heappop(max_heap)
#      -> Python usi line par tuple UNPACK karke neg_freq = -2 aur ch = 'e' alag-alag save kar deta hai

# 2. Negative se Positive & Final Answer:
#    - Heap mein (-freq, ch) sirf order ke liye daala tha (Max-Heap trick: -2 < -1, is liye max freq index 0 par)
#    - Pop ke baad: freq = -neg_freq  ->  -(-2) = 2  (asli positive count wapas mil gaya)
#    - Final chunk: result.append(ch * freq)  ->  'e' * 2 = "ee"

        freq = -neg_freq
        result.append(ch * freq)

    return "".join(result)


# --- Local Testing ---
if __name__ == "__main__":
    print(frequency_sort("tree"))      # Output: "eert" (ya "eetr")
    print(frequency_sort("cccaaa"))    # Output: "aaaccc" (ya "cccaaa")
    print(frequency_sort("Aabb"))      # Output: "bbAa" (ya "bbaA")

# --- Time & Space Complexity (LC 451) ---
# Time:  O(n + m log m) [count loop O(n) + m unique chars push/pop O(m log m); worst case m = n -> O(n log n)]
# Space: O(n)           [count dict max n chars + max_heap max n tuples + result list total length n]
