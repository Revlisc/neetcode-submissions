class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            x = abs(heapq.heappop(heap))
            y = abs(heapq.heappop(heap))

            if x != y:
                y = abs(y - x)
                heapq.heappush(heap, -y)
        
        return 0 if not heap else abs(heapq.heappop(heap))