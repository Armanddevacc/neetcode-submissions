class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        output, total_one = 0, 0
        for e in nums :
            total_one = total_one + 1 if e else 0
            output = max(output, total_one)
        return output