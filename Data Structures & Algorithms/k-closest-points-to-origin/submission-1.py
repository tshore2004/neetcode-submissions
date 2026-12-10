class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        out = []
        maxPoint = []
        x1, y1 = 0, 0
        for p2 in points:
            x2, y2 = p2[0], p2[1]

            dist = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
            heapq.heappush(maxPoint, (dist, p2))
            print(dist)
        
        while len(out) < k:
            dist, point = heapq.heappop(maxPoint)
            heapq.heappush(out, point)
        return out