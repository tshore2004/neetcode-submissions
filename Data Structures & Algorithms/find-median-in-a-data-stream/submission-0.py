class MedianFinder:

    def __init__(self):
        self.lower = []
        self.upper = []
        heapq.heapify(self.lower)
        heapq.heapify(self.upper)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lower, -num)
        val = heapq.heappop(self.lower)
        heapq.heappush(self.upper, -val)
        if len(self.upper) > len(self.lower):
            tmp = heapq.heappop(self.upper)
            heapq.heappush(self.lower, -tmp)

    def findMedian(self) -> float:
        out = 0.0
        if len(self.lower) == len(self.upper):
            return ((-self.lower[0] + self.upper[0])/2.0)

        else:
            return -self.lower[0]
