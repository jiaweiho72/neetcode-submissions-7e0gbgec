class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        """
        1 Jan 2027
        - given unique, return all permutations
        - questions gives narrow scope, only permutations of the same size

        - use a visited list to keep track of used. Permutation II when needs to keep sorted is useful
            - can't use set if got duplicates, just a index list
        """

        n = len(nums)
        visited = [False] * n
        result = []

        def dfs(cur_perm):
            if len(cur_perm) == n:
                result.append(cur_perm.copy())
                return

            for i in range(n):
                num = nums[i]
                if visited[i]:
                    continue
                visited[i] = True
                cur_perm.append(num)
                dfs(cur_perm)
                cur_perm.pop()
                visited[i] = False # clean up

        dfs([])

        return result






        """
        11 Oct 2026
        - permutations of size n. not different sizes xPx
        """

        n = len(nums)
        visited = [False] * n
        result = []

        def dfs(cur_list):
            if len(cur_list) == n:
                result.append(cur_list.copy())
            if len(cur_list) > n:
                return
            
            for j in range(n):
                if visited[j]:
                    continue
                cur_list.append(nums[j])
                visited[j] = True
                dfs(cur_list)
                cur_list.pop()
                visited[j] = False
        dfs([])
        return result








        """
        - return list of permutations

        special
        - need permutations of the remaining elements

        instead of using a nums list to keep track of which elements left for used (list slicing is costly)
        - used a visited boolean list to track which has been used
            - for loop just skips this element which is already in the current permutation path

        Time: O(n · n!)
        - n! permutations
        - cur.copy() is n

        Space
        cur → O(n)
        visited → O(n)
        recursion stack → O(n)
        result -> O(n · n!)

        """

        result = []
        n = len(nums)
        visited = [False] * n  # track which numbers are used

        def backtrack(cur):
            if len(cur) == n:
                result.append(cur.copy())
                return

            for i in range(n):
                if visited[i]:
                    continue
                visited[i] = True
                cur.append(nums[i])
                backtrack(cur)

                cur.pop()
                visited[i] = False

        backtrack([])
        return result







        """ 
        BAD example don't use, list slicing adds n
        19 jun 2026
        - return all -> backtracking

        - not just simple choose or don't choose at each step
            - each step you have multiple options to choose at each recursion as you can start from anywhere
        
        Time:
        note O(n^n * n^2)
            - as 
        Space:
        O(n) - recursion stack
        """

        result = []
        cur_list = []
        def backtracking(nums_left): # cur and the list left
            # base case:
            if not nums_left: # empty list
                result.append(cur_list.copy())
                return


            for i in range(len(nums_left)):
                num = nums_left[i]

                # add current num
                cur_list.append(num)
                backtracking(nums_left[:i] + nums_left[i+1:])

                # don't include (permutation you must include all elements, can't skip)
                cur_list.pop()
        
        backtracking(nums)
        return result



        