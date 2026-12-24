class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        return max area of water
        - two pointer, compare the current area
            - smaller side is the height
        - move forward the smaller one
            - because you already found for the small side the optimal which is the furthest possible bar from it
                - cause the opposite bar is either >= this side as the height is the min
        
        note: diff in distance. not lenght
        """

        n = len(heights)
        l, r = 0, n - 1
        max_area = 0

        while l < r: # not equal as need a difference to have length
            cur_dist = r - l
            min_height = min(heights[l], heights[r])
            max_area = max(max_area, cur_dist * min_height)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return max_area
            










        """
        4 apr 2026
        - Input: int array of heights
        - output: return max volume of water

        Solution
        - two pointer
        - move the side smaller next
            - because it has alr found the max volume for this height and distance
            - volume = min_height * distance
        
        5mins
        """

        max_vol = 0
        n = len(heights)
        l, r = 0, n - 1
        while l <= r:
            # check current volume
            cur_volume = min(heights[l], heights[r]) * (r - l)
            max_vol = max(max_vol, cur_volume)

            # update the next search
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        
        return max_vol







