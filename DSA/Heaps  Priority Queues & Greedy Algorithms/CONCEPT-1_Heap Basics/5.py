import heapq

def top_k_frequent (nums,k):
    count={}

    for num in nums:
        count[num]=count.get(num,0)+1
    min_heap=[]
    for num,freq in count.items():
        heapq.heappush(min_heap,(freq,num))

        if len(min_heap)> k :
            heapq.heappop(min_heap)

    return [num for (_,num) in min_heap]

# --- Local Testing ---
if __name__ == "__main__":       # order matter nahi karta
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))    # Output: [2, 1]
    print(top_k_frequent([1], 1))                   # Output: [1]
    print(top_k_frequent([4, 1, -1, 2, -1, 2, 3], 2))  # Output: [-1, 2]
             