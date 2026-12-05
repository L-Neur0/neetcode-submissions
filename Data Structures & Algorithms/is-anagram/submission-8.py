class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # for O(n) you need hashmap 
        freq1 = defaultdict(int)
        for c in s:
            freq1[c] += 1 
        freq2 = defaultdict(int)
        for c in t:
            freq2[c] += 1 
        return freq2 == freq1            
        