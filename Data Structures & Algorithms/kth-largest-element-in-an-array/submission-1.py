class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        26 Dec 2026
        - return kth largest
        - keep a min_heap of size k. Keep booting out the weakest link (smallest element)
            - this results in the top largest k
        """

        import heapq
        min_heap = []
        n = len(nums)
        for i in range(n):
            num = nums[i]
            if len(min_heap) < k: # initial filling
                heapq.heappush(min_heap, num)
            else:
                if num > min_heap[0]: # the leftmost of the heap is the root top
                    heapq.heappop(min_heap)
                    heapq.heappush(min_heap, num)

        return min_heap[0]






        """
        Idea: Max/min heap
        let n be the size of nums
        1) I will first build a max heap - O(n)
        2) I will pop K times - O(k * logn)
        - return the kth poped element
        """
        import heapq

        # Reverse to convert to max_heap
        max_heap = [-num for num in nums]
        heapq.heapify(max_heap) 

        # Pop K times
        result = 0
        for i in range(k):
            result = heapq.heappop(max_heap)
        return - result # Convert back to positive
