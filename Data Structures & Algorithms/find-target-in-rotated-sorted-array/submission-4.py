class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        26 Dec 2026
        - not about finding the min
        - return index of target, -1 if don't exists
        - binary search
            - if left
                move right if ...
            - if right

        m is the floor and biases the left side
        - if two digit, it will take the left digit
            - so still need to process the case where answer may be on the right
            - in two digit case, comparing left and mid will be comparing the same thing
                - this would lead to inaccurate side determination 
                    - so it will always bias one side and never compares the actual side
                    by comparing with the right
        """

        n = len(nums)
        l, r = 0, n - 1
        while l <= r:
            m = (l + r) // 2 

            if nums[m] == target:
                return m

            if nums[m] > nums[r]: # left: exceeds right limit -> is rotated on the left side
                # move right if answer is on right side. Or if still on the left side but is towards the right
                if target < nums[l] or target > nums[m]:
                    l = m + 1
                else:
                    r = m - 1

            else: # right side (also includes unrotated case)
                if target > nums[r] or target < nums[m]: # move left
                    """
                    for unrotated case, target > nums[r] not possible as it would have been flagged. Will be OOB
                    so it wil go the normal target and mid check
                    """
                    r = m - 1
                else:
                    l = m + 1

        return -1



        """
        4 apr 2026
        - return index of target found in nums or -1 if not found
        - all unique elements

        - right region
            - if m less than target -=> need larger
                - if target more than the right side, need to search leftwards
                - if smaller, search rightwards
            - if m more than target -> need smaller
                - just need to go leftwards

        30mins

        don't need to check if unrotated as the normal conditions would cover such cases
        - from you target vs middle check
        - getting min does not do that check
        """

        n = len(nums)
        l, r = 0, n - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            
            if nums[m] < nums[l]: # right region
                # when to go left: If target less than mid or target is on the left sorted side
                if nums[m] > target or target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
                
            else: # left region
                # these below checks help to clear cases where unrotated
                if nums[m] < target or target < nums[l]: # when to shift right
                    l = m + 1
                else:
                    r = m - 1

                    
        return -1