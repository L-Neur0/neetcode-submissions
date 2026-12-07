class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1 
        
        while l < r: 
            if s[l].lower().isalnum() and s[r].lower().isalnum():
                if s[l].lower() == s[r].lower():
                    l += 1 
                    r -= 1
                else:
                    return False 
            else: 
                if ord(s[l].lower()) < ord('a') or ord(s[l].lower()) > ord('z'):
                    l += 1 
                if ord(s[r].lower()) < ord('a') or ord(s[r].lower()) > ord('z'):
                    r -= 1 
        return True 
