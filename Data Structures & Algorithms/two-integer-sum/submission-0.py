class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i in range(len(nums)):
            num = nums[i]
            needed = target - num

            if needed in seen:
                if seen[needed] > i:
                    return [i, seen[needed]]
                else:
                    return [seen[needed], i]
            seen[num] = i
        