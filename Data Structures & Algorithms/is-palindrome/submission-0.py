class Solution:
    def isPalindrome(self, s: str) -> bool:
        leftPos = 0
        rightPos = len(s) - 1
        while rightPos > leftPos:
            while leftPos < rightPos and not s[leftPos].isalnum():
                leftPos += 1
            while leftPos < rightPos and not s[rightPos].isalnum():
                rightPos -= 1
            left = s[leftPos].lower()
            right = s[rightPos].lower()
            if left != right:
                return False
            leftPos += 1
            rightPos -= 1
        return True
        