# LC 703 - Kth Largest Element in a Stream: Har naya number add hone ke baad ab tak ka kth sabse bada number return karna hai.
import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k                    # 'k' yahan local hai (function khatam = gayab), is liye self.k mein save kiya
        self.heap = nums  #imp point idr hm self.kuch bhi name rakh sakte hn jo hamne neche har jagah kese ke liye implement karna ha jese
        # self.heap rakh diya nums ke liye 
        heapq.heapify(self.heap)

        # __init__ sirf 1 baar chalta hai; while loop shuru ki saari extra chhoti values nikal kar size k banata hai
        while len(nums) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)  # Har call par 1 naya item aata hai (size k se k+1 ho sakta hai)

        # 'while' nahi 'if' kyunke 1 hi item aaya hai; aur 'k' yahan exist nahi karta is liye 'self.k' use kiya
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)    # Sabse chhota nikala taake heap wapas size k ka rahe

        return self.heap[0]             # Top-k mein sabse chhota = exact kth largest

# --- Time & Space Complexity (LC 703) ---
# __init__: Time O(n log n) [heapify O(n) + while loop mein n-k pops * O(log n)] | Space O(k) [heap mein max k elements store rehte hain]
# add(val): Time O(log k)   [push/pop sirf k+1 size ke heap par]                 | Space O(1) [koi nayi list nahi banti]

# --- Local Testing ---
if __name__ == "__main__":
    k = 3
    nums = [4, 5, 8, 2]
    kth = KthLargest(k, nums)
    print(kth)

    print(kth.add(3))   # Output: 4
    print(kth.add(5))   # Output: 5
    print(kth.add(10))  # Output: 5
    print(kth.add(9))   # Output: 8
    print(kth.add(4))   # Output: 8

