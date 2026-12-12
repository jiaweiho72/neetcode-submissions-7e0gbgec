class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        """
        return missing number not in [0,n]
        - O(1) space

        properties
        - XOR: exclusive or. 1 if diff, 0 if same
        - if two identical numbers -> xor is 0

        idea
        - XOR the entire 0 to n
        - then for each num, XOR to the above
            - duplicates already in the above will be 0 and cancelled out
            - remaining is the element not duplicate (not in the nums)
        """

        # 1) get xor sum for 0 to n
        xor_sum = 0 # zero xor zero = zero
        n = len(nums)
        for i in range(n + 1): # plus 1 as one is not in nums
            xor_sum ^= i

        # 2) compare with nums -> remove duplicates -> end with element not in nums
        for num in nums:
            xor_sum ^= num
        
        return xor_sum







