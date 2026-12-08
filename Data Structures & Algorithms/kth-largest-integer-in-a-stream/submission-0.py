class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kOut = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)



    def add(self, val: int) -> int:
        if len(self.heap) < self.kOut:
            heapq.heappush(self.heap, val)
        elif len(self.heap) == self.kOut and val < self.heap[0]:
            return self.heap[0]
        elif len(self.heap) == self.kOut and val > self.heap[0]:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        return self.heap[0]
