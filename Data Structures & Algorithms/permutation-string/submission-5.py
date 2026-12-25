class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        26 Dec 2026
        - true if permutation of s1 inside of s2
        
        - try windows in s2 to see if can match s1
            - keep track of a dictionary for the counts of each letter
            - strings contains only lower case letters -> just use a list for ordinal alphabets
        - can compare dictionaries
        """
        from collections import Counter
        s1_dict = dict(Counter(s1))

        n1, n2 = len(s1), len(s2)
        # 0) precheck
        if n1 > n2: # invalid
            return False
        
        # 1) init window
        s2_dict = dict(Counter(s2[:n1]))
        # check current window
        if s1_dict == s2_dict:
            return True

        # 2) main loop
        for r in range(n1, n2):
            l = r - n1

            # add the right side
            s2_dict[s2[r]] = s2_dict.get(s2[r], 0) + 1

            # remove the left side
            s2_dict[s2[l]] -= 1
            if s2_dict[s2[l]] == 0: # remove if 0
                s2_dict.pop(s2[l])

            if s1_dict == s2_dict:
                return True
        
        return False

            




        





        """
        4 apr 2026
        notes
        - output: boolean
            - if s2 contains permutation of s1
            - aka permutation of s1 exists in s2
        - permutation -> count of characeters the same (window size = len(s1))
        - fixed window size = len(s1)
        - lowercase letters

        mistakes
        - need one additional check again at the end or at the start


        30mins
        """
        from collections import Counter
        l1 = len(s1)
        l2 = len(s2)
        if l1 > l2:
            return False

        # init
        s1_count = Counter(s1)
        s2_count = {}
        for i in range(l1):
            c = s2[i]
            s2_count[c] = s2_count.get(c, 0) + 1

        # main loop
        for r in range(l1, l2):
            cur = s2[r]
            l = r - l1
            if s1_count == s2_count:
                return True
            
            # movement right - decrement left
            s2_count[s2[l]] -= 1
            if s2_count[s2[l]] == 0:
                s2_count.pop(s2[l])
            s2_count[cur] = s2_count.get(cur, 0) + 1  

        # need extra check after as you last change is not checked  
        if s1_count == s2_count:
            return True
        return False # if nothing found






