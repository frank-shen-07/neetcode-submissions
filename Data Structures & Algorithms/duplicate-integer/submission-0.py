class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr_len = len(nums)
        newset = set(nums)
        set_len = len(newset)
        if arr_len != set_len:
            return True
        else:
            return False
        