class Solution:
    def countBits(self, n: int) -> List[int]:
        res = 0 
        output = [0] * ( n+1)
        for i in range(n +1):
            n = i
            while n: 
                res += n % 2 
                n = n >> 1
            output[i] = res
            res = 0

        return output
