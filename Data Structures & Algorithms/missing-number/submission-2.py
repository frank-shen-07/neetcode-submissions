class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        remainder = n * (n + 1) // 2
        for i in nums:
            remainder -= i
        return remainder