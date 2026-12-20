class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        20 Dec 2026
        - min k eating speed in order to finish all piles within h hours
        - each hour can only eat k bananas. Max can only eat one pile per hour

        idea binary search for optimal k

        the max possible speed is to eat the largest pile size per hour
        - cause it is only possible to only eat one pile per hour and not more. So max speed is every hour handle one pile
        
        k min is eat 1 banana
        """

        n = len(piles)
        l, r = 1, max(piles) # max k is the highest value of piles - because you can only eat from one pile per hour
        min_k = float('inf')
        while l <= r:
            # try this speed k
            k = (l + r) // 2

            time_taken = 0
            for i in range(n):
                pile = piles[i]
                time_taken += math.ceil(pile / k) # take the ceiling
            
            if time_taken <= h: # is valid candidate - but can try find smaller for more optimal
                min_k = min(k, min_k)
                r = k - 1
            else: # invalid -> need a faster k
                l = k + 1

        return min_k








        """
        4 apr 2026

        notes
        - h time to complete bananas
        - decide bph k
        - you can't eat more than one pile per iteration

        return
        - MIN k to still complete all bananas within h hours

        - we are finding a min value of k where finish all piles in < h hours
            - bruteforce search trying all values of k 
                min = 0, max = max(piles)
            - speed up the search using BS
                - each time calculate time to complete forlooping through piles

        # 10mins
        """

        n = len(piles)
        # min is 1 to avoid 0 error and logically is not possible
        l, r = 1, max(piles) # range of possible values of speed k
        min_speed = float('inf')
        while l <= r:
            m = (l + r) // 2
            time_taken = 0
            for pile in piles:
                time_taken += math.ceil(pile / m)
            
            if time_taken <= h: # valid but you want try smaller value of speed
                min_speed = min(min_speed, m)
                r = m - 1
            else: # time_taken > h: overshot, need to increase speed to make faster
                l = m + 1

        return min_speed






