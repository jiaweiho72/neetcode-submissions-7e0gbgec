class Solution:
    def partition(self, s: str) -> List[List[str]]:
        """
        2 Jan 2027
        - return all possible palindrome substring
        - backtracking
            - if palindrome continue else stop
        - options

        idea
        - try every combination and check if palindrome
        - each recursion
            - try to extend as much as possible to make it a palindrome starting from current index

        - start at every index and fan out
            - not for this question:
                - it is not asking to find all the palindromes in this string
                - but instead it is asking you to split into palindromes
                - return all possible combinations of splits of different palindromes combinations
        """
        from functools import cache

        result = []
        n = len(s)

        @cache
        def is_palindrome(l, r):
            while l <= r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def dfs(i, cur_list):
            if i > (n - 1): # reached end
                result.append(cur_list.copy())
                return

            for j in range(i, n):
                if not is_palindrome(i, j):
                    continue
                cur_list.append(s[i:j+1])
                dfs(j + 1, cur_list)
                cur_list.pop()

        dfs(0, [])
        return result






        """
        10 Aug 2026
        - split s into palindrome substings
        - return all possible lists

        Idea backtracking
        - try letter and add if it is a valid palindrome
        - palidrome checker helper function

        dfs(i, cur_str): # index of s
            # base case


            for j in range(i, n):
                check if cur_str+s[j] is a palindrome
        """

        n = len(s)
        def is_palindrome(start, end):
            l, r = start, end
            while l < r: # odd case == does not matter as it is the same element -> confirm equal
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        result = []
        def dfs(start, cur_path):
            if start == n: # out of bounds -> used all elements -> valid
                result.append(cur_path.copy())

            for end in range(start, n):
                """
                the options are not elements from i to n
                the option is current string choice of s[i:j+1], s[i:j+2] ....
                """
                if not is_palindrome(start, end):
                    continue
                
                cur_path.append(s[start:end + 1])
                dfs(end + 1, cur_path)
                cur_path.pop()
        dfs(0, [])
        return result










