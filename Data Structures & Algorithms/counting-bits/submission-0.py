class Solution:
    def countBits(self, n: int) -> List[int]:
        """
        return count of 1 in numbers from 0 to n
        """
        output = []
        for num in range(n + 1):
            one_count = 0
            for j in range(31): # bits
                if 1 & (num >> j):
                    one_count += 1
            output.append(one_count)
        
        return output