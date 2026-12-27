import heapq

def frequency_sort(s):
    count={}
    for ch in s :
        count[ch]=count.get(ch,0)+1

    max_heap=[]    
    for ch,freq in count.items():
        heapq.heappush(max_heap,(-freq,ch))
    result=[]
    while max_heap:
        neg_freq,ch=heapq.heappop(max_heap)
        freq=-neg_freq
        result.append(ch*freq)
    return "".join(result)    


# --- Local Testing ---
if __name__ == "__main__":
    print(frequency_sort("tree"))      # Output: "eert" (ya "eetr")
    print(frequency_sort("cccaaa"))    # Output: "aaaccc" (ya "cccaaa")
    print(frequency_sort("Aabb"))      # Output: "bbAa" (ya "bbaA")

# --- Time & Space Complexity (LC 451) ---
# Time:  O(n + m log m) [count loop O(n) + m unique chars push/pop O(m log m); worst case m = n -> O(n log n)]
# Space: O(n)           [count dict max n chars + max_heap max n tuples + result list total length n]

