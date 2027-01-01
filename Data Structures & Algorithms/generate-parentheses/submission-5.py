class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        1 Jan 2027
        - well formed
            - at no time there should be more close than open
            - at the end when size is 2n, ensure that count of open and close are the same
            can be ()() where no overlap
        each time you append to a string is O(n). Use list instead and join at the end

        input options is only open or close, no list of numbers (no need index i)
        """

        result = []
        def dfs(cur_list, open_count):
            cur_length = len(cur_list)
            closed_count = cur_length - open_count

            if closed_count > open_count: # invalid
                return
            if cur_length == (2 * n):
                if closed_count == open_count:
                    result.append(''.join(cur_list))
                # Not just early return, return now to prevent continuing useless search
                return

            # 1) try open
            cur_list.append("(")
            dfs(cur_list, open_count + 1)
            cur_list.pop()

            # 2) try closed
            cur_list.append(")")
            dfs(cur_list, open_count)
            cur_list.pop()

        dfs([], 0)
        return result




        """
        17 Oct 2026
        return all n pairs parenthese
        """

        result = []
        cur_path = []

        def dfs(open_count, closed_count):
            if closed_count > open_count: # invalid and should not continue
                return
            if open_count == closed_count == n:
                result.append(''.join(cur_path.copy()))
                return
            if open_count > n or closed_count > n:
                return
            
            # only two choices
            cur_path.append("(")
            dfs(open_count + 1, closed_count)
            cur_path.pop()
            
            cur_path.append(")")
            dfs(open_count, closed_count + 1)
            cur_path.pop()
        
        dfs(0,0)
        return result

        















        """
        3 Aug
        Pattern
        - return all permutation -> backtracking
        - well formed 
            - at the end -> must be closed -> equal number of open and close at the end
            - at any point of time, you can never have more close than open

        backtracking
        - args : closed/open count
        - return -> empty
            # - boolean if valid parentheses
        - main recursion
            - base case: open == close count == n (no of pairs)
            - try open and try close. There is no option to not choose (no skipping)
            invalid cases
                - open is less than closed
                - open is more than n (n pairs so should have less than n open)
                - closed is more than n (first case already handled)

        * use a stack as it is more efficient 

        Time: O(2^2n * n)
        - every recursion two options. 2^2n = 4^n
        - * n for the base leaf node join (negligible)

        Space: O(n)
        - recursion stack
        - result is each string max = 2n
            and there are 4^n leaf nodes
            - so 4^n * n
        """
        result = []
        cur_stack = []

        def dfs(open_count, closed_count):
            # base case
            if open_count == closed_count == n: # valid
                result.append(''.join(cur_stack))
                return
            if (
                open_count < closed_count
                or open_count > n
            ):
                return 
            
            # 1) Try add an open
            cur_stack.append("(")
            dfs(open_count + 1, closed_count)
            cur_stack.pop()

            # 2) Try add a close
            cur_stack.append(")")
            dfs(open_count, closed_count + 1)
            cur_stack.pop()

        dfs(0, 0)
        return result








        """
        9 Apr 2026
        Pattern
        - return all permutation -> backtracking
        - well formed 
            - at the end -> must be closed -> equal number of open and close at the end
            - at any point of time, you can never have more close than open

        backtracking
        - global variable
            - current string
        - params
            - closed/open count
        - return 
            - empty return
            # - boolean if valid parentheses

        every step there are two choices -> open or close
        - no skipping
        """

        cur_str = ""
        result = []
        final_length = n * 2
        def backtracking(closed_count):
            nonlocal cur_str
            cur_len = len(cur_str)
            open_count = cur_len - closed_count

            if cur_len == final_length: # out of bounds -> check
                if closed_count == open_count:
                    result.append(cur_str)

                return 
            
            # invalid cases with early return 
            if (
                closed_count > open_count
                or closed_count > n
                or open_count > n
            ):
                return
            
            cur_str += "("
            backtracking(closed_count)

            cur_str = cur_str[:-1]
            cur_str += ")"
            backtracking(closed_count + 1)
            cur_str = cur_str[:-1]

        backtracking(0)
        return result


