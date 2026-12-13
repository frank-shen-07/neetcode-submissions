class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo = 1
        hi = max(piles)
        result = hi

        while lo <= hi:
            mid = lo + (hi - lo) // 2

            if self.check(piles, mid, h) == True:
                #then we can check for the smaller values
                result = mid
                hi = mid - 1
            else:
                lo = mid + 1
        
        return result


    def check(self, arr: List[int], mid: int, k: int) -> bool:
        totalHours = 0
        for i in range(len(arr)):
            totalHours += (arr[i] + mid - 1) // mid

        return totalHours <= k