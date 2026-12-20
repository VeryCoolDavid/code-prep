from collections import defaultdict
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = defaultdict(int)
        for t in tasks:
            counts[t] += 1
        maxHeap = [ -count for count in counts.values()]
        heapq.heapify(maxHeap)
        q = deque() # pairs of [-count,idleTime]
        time=0
        while maxHeap or q:
            time +=1
            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    q.append([count,time+n])
            if q and q[0][1] == time:
                heapq.heappush(maxHeap,q.popleft()[0])
        return time