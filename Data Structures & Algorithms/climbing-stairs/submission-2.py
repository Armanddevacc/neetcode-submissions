class Solution:
    cache = {}
    def climbStairs(self, n: int) -> int:
        if n <= 2 :
            return n
        out = 0
        
        if n-1 in self.cache:
            out += self.cache[n-1]
        else :
            n_1 = self.climbStairs(n-1) 
            self.cache[n-1] = n_1
            out+=n_1
        if n-2 in self.cache:
            out += self.cache[n-2]
        else :
            n_2 = self.climbStairs(n-2) 
            self.cache[n-2] = n_2
            out += n_2
        return out