class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        19 Dec 2026
        - return result array. where result[i] is no of days after ith day before a warmer temp appears in future
            - 0 if no warmer day
        
        idea
        - keep a stack and keep adding if it is decreasing (decreasing stack)
        - the moment first increase -> every index from the last point with update this day from that index
        as the no of days to first warm temp
            - keep popping elements while the new element is still more than the stack top
            - the new element can be any number so it can be the answer for any no of previous
                elements. Just needs to be actually greater than them
        """

        stack = []
        n = len(temperatures)
        result = [0] * n

        for i in range(n):
            temp = temperatures[i]
            while stack and stack[-1][0] < temp:
                cur_temp, cur_index = stack.pop()
                result[cur_index] = i - cur_index
            stack.append([temp, i])

        return result












        """
        4 apr 2026
        - return result array where i is no of days after the ith day before a warmer temp appears
            - if no warmer -> set to 0

        idea
        - monotonic decreasing stack
            - keep adding to stack if the temp is less than or equal (decreasing)
            - if hit higher -> mark that as the first warmer weather for all the previous days in the stack
                - pop them off to not process them in again
                - thus, you need to keep track of index too
        """

        n = len(temperatures)
        result = [0] * n
        stack = []

        for i in range(n):
            cur_temp = temperatures[i]
            while stack and cur_temp > stack[-1][0]:
                temp, index = stack.pop()
                result[index] = i - index
            stack.append((cur_temp, i))

        return result