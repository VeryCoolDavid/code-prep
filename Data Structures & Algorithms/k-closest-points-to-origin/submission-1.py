class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        for x,y in points:
            dist = (x**2) + (y**2)
            heapq.heappush(minHeap, [dist,x,y])
        res = []
        if minHeap:
            for _ in range(k):
                coordinates = heapq.heappop(minHeap)
                res.append([coordinates[1],coordinates[2]])   
        return res