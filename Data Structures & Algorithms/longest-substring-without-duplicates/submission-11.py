class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr = 0
        l = 0
        best = 0
        seen = set()

        for r, char in enumerate(s):
            while char in seen:
                seen.remove(s[l])
                l += 1
            seen.add(char)
            best = max(best, r - l + 1)
        
        return best