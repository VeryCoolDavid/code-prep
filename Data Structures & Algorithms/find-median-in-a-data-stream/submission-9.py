class MedianFinder:

    def __init__(self):
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        ##first insert into the max heap
        heapq.heappush(self.small, -1* num)

        ##check if both the heaps are none and if they are in the right heap i.e.. small<=large
        if self.small and self.large and (-1* self.small[0] > self.large[0]):
            top= -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, top)
        
        ## now we check if they have unequal length, remove and add in their respective heaps, at most they can be only different by 1.
        if len(self.small) > len(self.large)+1:
            top= -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, top)
        if len(self.large) > len(self.small)+1:
            top= heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * top)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.small) < len(self.large):
            return self.large[0]
        else:
            return (-1 * self.small[0] + self.large[0]) / 2 
        