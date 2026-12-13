class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_set = set()
        left = 0
        longest_len = 0

        for right in range(len(s)):
            while s[right] in hash_set:
                hash_set.remove(s[left])
                left += 1
            
            hash_set.add(s[right])
            longest_len = max(longest_len, right - left + 1)

        return longest_len
            


