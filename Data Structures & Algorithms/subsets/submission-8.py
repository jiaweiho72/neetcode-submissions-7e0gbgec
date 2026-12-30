class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        31 Dec 2026
        - return all possible subsets. Ensure no duplicates

        - try every item in every level
            - can't reuse so next dfs call index + 1
        - order does not matter, so just use an item once and at one position and never use it and any items infront ever

        once you use a number, you don't want to reverse search again and use previous elements
        - only move right

        if not you get [1,2,3] and [1,3,2] which are duplicates

        1->2->3 handled, so if 1->3, don't move back to 2 as 2->3 is already accounted
        """

        n = len(nums)

        result = []
        def backtracking(i, cur_set):
            result.append(cur_set.copy())

            for j in range(i, n):
                cur_set.append(nums[j])
                backtracking(j + 1, cur_set)
                cur_set.pop()
        
        backtracking(0, [])

        return result







        """
        3 Oct 2026
        - subsets of nums (any size). given list no duplicates

        """
        n = len(nums)
        result = []

        def dfs(i, cur_subset): # use i and visit the other neighbours
            # no base case -> adding all
            result.append(cur_subset.copy())

            for j in range(i, n):
                # use current j or don't use
                cur_subset.append(nums[j])
                dfs(j + 1, cur_subset)
                cur_subset.pop()

        dfs(0, [])
        return result







        """
        9 Sep
        - return all possible subsets - must not contain duplicates
            - nums are unique integers so no need

        backtracking
        - dfs(i) where i is which part of nums
        - keep track of global result list

        time: O(2^n)
        space: O(2^n) output list
        09:21
        """

        subsets = []
        n = len(nums)

        def dfs(i, cur_subset):
            # save every combination -> no base case
            subsets.append(cur_subset.copy())

            for j in range(i, n):
                cur_subset.append(nums[j])
                dfs(j + 1, cur_subset)
                cur_subset.pop()

        dfs(0, [])
        return subsets


        










        """
        9 Aug
        """
        n = len(nums)

        result = []
        def dfs(i, cur_path):
            # no base case - every path copy down
            result.append(cur_path.copy())

            for j in range(i, n):
                cur_path.append(nums[j]) # choose
                dfs(j + 1, cur_path)
                
                cur_path.pop() # skip
        
        dfs(0, [])
        return result




        """
        23 July 2026
        - all possible subsets (varying sizes) -> backtracking
        - must not contain duplicate subsets

        backtracking(i)
        - external list
        - add or don't add current item (as it is not fixed size and list can be any size)
            - add + dfs
            - remove + dfs
        - to prevent duplicates
        - given elements are unique -> no chance of duplicates

        Time: O(2^n * n)
        - n for the list copy at the leaf node
        - 2 choices
            - n depth
                - 2^n leaf nodes
        Space: O(n*2^n)
        - insignificant
            - cur_set O(n)
            - recusion stack O(n)
        - 2^n subsets
            - *n as each subset is on average n/2


        """

        cur_set = []
        n = len(nums)
        result = []
        def backtracking(i):
            if i >= n: # out of bounds
                result.append(cur_set.copy())
                return
            
            cur = nums[i]
            # use
            cur_set.append(cur)
            backtracking(i + 1)

            # don't use
            cur_set.remove(cur)
            backtracking(i + 1)
        backtracking(0)
        return result




        
        """
        7 apr 2026 after apple
        - return all possible subsets
        - solution must not contain duplicates
        - result includes empty set

        if nums is not unique -> possibility of duplicates
        - like 1, 1
        
        why backtracking, needs to return every combination so can't skip some like in DP
        """

        cur = []
        result = []
        n = len(nums)
        def backtracking(i):
            if i >= n:
                # out of bounds = end = add to result
                result.append(cur.copy())
                return 
            
            # include current num
            cur.append(nums[i])
            backtracking(i + 1)

            # exclude current num
            cur.pop()
            backtracking(i + 1)
            return

        backtracking(0)
        return result





