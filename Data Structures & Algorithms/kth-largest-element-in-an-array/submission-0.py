class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        '''
        understand:
        look through array, find the kth largest.

        process:
        sort the array and just return array in the k index
        o(k x n)
        you could also use a priorty queue of size k. and build it  against every element
        you are adding nms in the queue if it is greter inset push to front
        if it less you push back
        if queue is full and it is less than back don't do anything
        if it is more than back push

        with a heap.
        o klog(n)
        covert the list into a heap
        then we find the max heap(- val)
        we are also [pooping from the heap
        and we only do this k times]

                 
           -3 
           / \
          -2 -1
        '''

        import heapq

        heap = [ -i for i in nums]
        heapq.heapify(heap)

        for i in range(k):
            max_num = heapq.heappop(heap)
        return -max_num
        
        