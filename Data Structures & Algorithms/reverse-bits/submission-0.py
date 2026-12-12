class Solution:
    def reverseBits(self, n: int) -> int:
        """
        reversing bits -> rightmost shift to the left by 31

        shift each bit to the left by x
        """
        result = 0 # all zeros
        for i in range(32):
            cur_bit = (n >> i) & 1 # get current rightmost value
            reversed_bit = cur_bit << (31 - i)
            result = result | reversed_bit

        return result
        


