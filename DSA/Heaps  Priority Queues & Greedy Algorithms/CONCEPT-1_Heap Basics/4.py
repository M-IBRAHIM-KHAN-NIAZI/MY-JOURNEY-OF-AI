import heapq

def k_closest(points,k):
    max_heap=[]

    for x,y in points:
        dis=x*x + y*y
        heapq.heappush(max_heap,(-dis,x,y))

        if len(max_heap)> k:
            heapq.heappop(max_heap)

    return [[x,y] for (_,x,y) in max_heap] 
# --- Local Testing ---
if __name__ == "__main__":
    print(k_closest([[1, 3], [-2, 2]], 1))                # Output: [[-2, 2]]
    print(k_closest([[3, 3], [5, -1], [-2, 4]], 2))       # Output: [[-2, 4], [3, 3]]
    print(k_closest([[0, 1], [1, 0]], 2))            
