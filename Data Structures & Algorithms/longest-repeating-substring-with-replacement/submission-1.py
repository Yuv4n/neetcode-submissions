class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l = 0
        maxf = 0
        best = 0

        for r, char in enumerate(s):
            count[char] = count.get(char, 0) + 1
            maxf = max(maxf, count[char])
            while (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        
        return best 