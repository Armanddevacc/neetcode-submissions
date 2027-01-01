class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = [0, 0, 0]
        for e in nums :
            counts[e] += 1

        i = 0
        for color in range(len(counts)):
            for _ in range(counts[color]):
                nums[i] = color
                i+=1