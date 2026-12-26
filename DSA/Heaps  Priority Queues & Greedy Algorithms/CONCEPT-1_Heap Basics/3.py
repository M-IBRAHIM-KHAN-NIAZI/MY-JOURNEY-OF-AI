import heapq

def find_kth_largest(nums,k):
    min_heap=[]

    for num in nums:
        heapq.heappush(min_heap,num)

        if len(min_heap) >k :
           heapq.heappop(min_heap)

    return min_heap[0]      

if __name__ == "__main__":
    print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))           # Output: 5
    print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # Output: 4
    print(find_kth_largest([10], 1))                         # Output: 10
