class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = []
        count = [-c for c in Counter(tasks).values()] 
        heapq.heapify(count)
        time = 0
        queue = deque()
        while count or queue:
            if count:
                t = heapq.heappop(count)
                t+=1
                if t<0:
                    queue.append((time+n, t))
            while queue and queue[0][0] <= time:
                tmp = queue.popleft()
                heapq.heappush(count, tmp[1])
            time += 1

        return time
        
