class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = defaultdict(int)
        maxLen = 0
        l = 0

        for r in range(0, len(s)):
            mp[s[r]] += 1 

            if (r - l + 1) - max(mp.values()) <= k:
                # valid 
                maxLen = max(r - l + 1, maxLen)

            while (r - l + 1) - max(mp.values()) > k:
                mp[s[l]] -= 1
                l += 1

        return maxLen



