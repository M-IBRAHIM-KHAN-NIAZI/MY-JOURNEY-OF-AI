import heapq

def last_stone_weight(stones):
    heap=[-s for s in stones]
    heapq.heapify(heap)

    while len(heap)>1:
        first=-heapq.heappop(heap)
        second=-heapq.heappop(heap)

        if first!= second :
            heapq.heappush(heap,-(first-second))

    return -heap[0] if heap else 0 


# --- Local Testing ---
if __name__ == "__main__":
    stones_1 = [2, 7, 4, 1, 8, 1]
    print(last_stone_weight(stones_1))  # Output: 1

    stones_2 = [5, 5]
    print(last_stone_weight(stones_2))  # Output: 0

    stones_3 = [9]
    print(last_stone_weight(stones_3))  # Output: 9