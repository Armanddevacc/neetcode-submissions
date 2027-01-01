class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        output = 0
        total_one = 0
        for e in nums :
            if e == 1 :
                total_one +=1
            else :
                output = max(total_one, output)
                total_one = 0
        return max(total_one, output)