class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        i = 0
        out = [-n for n in nums]
        heapq.heapify(out)
        while i<k:
            
            num = heapq.heappop(out)
            i+=1
        


        return -num