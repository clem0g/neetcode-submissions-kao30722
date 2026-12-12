class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        '''
        understand:
        we are given points. look for point closest to [0,0]. add it to a list. remove it from orignal list and do it k times
        
        process:
        heaps.

        make new list of (distances, points)
        heapify our list

        res = 
        for k times
            add heap pop to res
        return res

        make new list of (distances, points)
        heapify our list

        heap = []
        for i in rangepoints
            calculate distance
            if  heap < k:
                add heap push (distance, index)
            if heap[0][0] < i:
                heap pop
                heap push (distance, index)
        return re
        '''
        import heapq

        heap = []
        for i in range(len(points)):
            distance = (0 - points[i][0])**2 + (0 - points[i][1])**2
            if len(heap) < k:
                heapq.heappush(heap,(-distance, i))
            elif  -distance > heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap,(-distance, i))

        res = []
        for i in range(len(heap)):
            res.append(points[heap[i][1]])
        return res
        
        