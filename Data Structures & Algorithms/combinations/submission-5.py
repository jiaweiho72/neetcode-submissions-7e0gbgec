class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        """
        1 Jan 2027
        - return all combinations of k numbers from given range of [1,n]
        - combination -> no order
            - let only one path handle the current number and onwards
                - don't allow future paths to go backwards again to this current number
        """
        result = []

        def dfs(i, cur_comb):
            if len(cur_comb) == k:
                result.append(cur_comb.copy())
                return
            elif len(cur_comb) > k: # early return
                return
            
            for j in range(i, n + 1):
                cur_comb.append(j)
                dfs(j + 1, cur_comb)
                cur_comb.pop()
        
        dfs(1, [])
        return result
        



        """
        11 Oct 2026
        - return all combinations
        - no input -> all distinct
            - input from 1 to n

        must choose k numbers
        """
        result = []

        def dfs(i, cur_list):
            if len(cur_list) == k:
                result.append(cur_list.copy())
                return
            if len(cur_list) > k:
                return
            # don't need to check for OOB n as it will just not run the below loop

            for j in range(i, n + 1):
                cur_list.append(j)
                dfs(j + 1, cur_list)
                cur_list.pop()

        dfs(1, [])
        return result









        """
        11 Sep 2026
        - return all possible combinations of k numbers chosen from 1-n

        go through every 1-n
        - inclusive of n
        - instead of returning all sizes like in combination
            - add to result list only when size == k
        - input no duplicate so no need to handle and skip


        idea of forloop
        - once you choose this element j, you never choose it again
            - so the search space decreases.
            - don't include it or the previous elements
                - previous one is handled by previous elements
            like you choose j for current
            - there won't be another exact case where the front part is the same and it choose j again, not possible
                    1,2,3
                    / | \
                   1  2  3
                  /   |
                 2    1
            - don't go back to previous elements because choosing it will cause a 1,2 and 2,1
                - if select 1, let that pass handle ALL the combinations with 1
                    - other paths should not contain 1
                - branching this out, previous elements won't 
                - basically if choose current element, it will handle all combinations after it. 
                    other paths should not tou
            - go forward and not backtrack or you will reprocess your parent
        time: O(2^n) 
        space: O(2^n) stack
        10mins
        """
        result = []
        def dfs(i, cur):
            # 1) base case
            if len(cur) == k:
                result.append(cur.copy())
                return

            # 2) main loop
            for j in range(i, n + 1): # j includes i too
                # NA - violates constraint

                # add current j element
                cur.append(j)
                dfs(j + 1, cur)
                cur.pop()

        dfs(1, [])
        return result





