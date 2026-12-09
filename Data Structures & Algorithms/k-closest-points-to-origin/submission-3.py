import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            dist = -(x**2 + y**2)
            if len(heap) < k:
                heapq.heappush(heap, (dist, (x,y)))
                continue
            if len(heap) >= k and heap[0][0] < dist:
                heapq.heappop(heap)
                heapq.heappush(heap, (dist, (x,y)))

        return [i[1] for i in heap]