class Solution:
    def addBinary(self, a: str, b: str) -> str:
        """
        go through from the rightside and if sum is 2, carryover
        - if 1 + 1 -> 10
        - 
        """

        na, nb = len(a), len(b)
        ia, ib = na - 1, nb - 1

        carryover = 0
        result = ""
        while ia >= 0 or ib >=0:
            num_a = num_b = 0
            if ia >= 0:
                num_a = int(a[ia])
            if ib >= 0:
                num_b = int(b[ib])

            cur_sum = num_a + num_b + carryover
            if cur_sum % 2 == 0: # if even -> 0 at current
                result = "0" + result
            else: # if odd
                result = "1" + result

            if cur_sum < 2: # no carryover
                carryover = 0
            else:
                carryover = 1
            
            ia -= 1
            ib -= 1
        
        if carryover:
            result = "1" + result

        return result





