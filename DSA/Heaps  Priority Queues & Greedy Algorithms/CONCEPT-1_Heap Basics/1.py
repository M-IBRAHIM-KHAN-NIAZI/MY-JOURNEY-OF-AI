# LC 703 - Kth Largest Element in a Stream: Har naya number add hone ke baad ab tak ka kth sabse bada number return karna hai.
import heapq

class Kth_Largest:
    def __init__(self,k,nums):
        self.k=k
        self.heap=nums

        heapq.heapify(nums)

        while len(self.heap)>k:
            heapq.heappop(nums)

    def add (self,val):
        heapq.heappush(self.heap,val)

        if len(self.heap)> self.k :
            heapq.heappop(self.heap)

        return self.heap[0] 

# --- Local Testing ---
if __name__ == "__main__":
    k = 3
    nums = [4, 5, 8, 2]
    kth = Kth_Largest(k, nums)
    print(kth)

    print(kth.add(3))   # Output: 4
    print(kth.add(5))   # Output: 5
    print(kth.add(10))  # Output: 5
    print(kth.add(9))   # Output: 8
    print(kth.add(4))   # Output: 8






         