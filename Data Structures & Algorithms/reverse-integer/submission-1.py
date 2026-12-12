class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  #  2147483647
        INT_MIN = -(2**31)  # -2147483648

        res = 0
        while x != 0:
            # Use math.fmod and int(x / 10) so negative numbers truncate toward zero
            # (e.g., -123 -> digit -3 and remaining -12), matching C/Java behavior
            digit = int(math.fmod(x, 10))
            x = int(x / 10)

            # Check positive overflow before executing res = res * 10 + digit
            if res > INT_MAX // 10 or (res == INT_MAX // 10 and digit > 7):
                return 0

            # Check negative overflow before executing res = res * 10 + digit
            if res < int(INT_MIN / 10) or (res == int(INT_MIN / 10) and digit < -8):
                return 0

            res = res * 10 + digit

        return res
