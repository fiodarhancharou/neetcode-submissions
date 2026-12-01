class Solution:
    import heapq
    def lastStoneWeight(self, stones: List[int]) -> int:
        neg_stones = [-i for i in stones]
        heapq.heapify(neg_stones)
        while len(neg_stones) > 1:
            x, y = heapq.heappop(neg_stones), heapq.heappop(neg_stones)
            diff = abs(x - y)
            if diff:
                heapq.heappush(neg_stones, -diff)
        return -neg_stones[0] if neg_stones else 0


            