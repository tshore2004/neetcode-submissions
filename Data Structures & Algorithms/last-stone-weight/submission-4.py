class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)
        stoneCount = len(max_heap)
        while len(max_heap) >= 2:
            heaviest = heapq.heappop(max_heap)
            nextHeaviest = heapq.heappop(max_heap)

            if heaviest == nextHeaviest:
                continue
            elif heaviest <= nextHeaviest:
                heapq.heappush(max_heap, heaviest - nextHeaviest)
        if len(max_heap) == 0:
            return 0
        return -max_heap[0]