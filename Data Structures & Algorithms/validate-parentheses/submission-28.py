class Solution:
    def isValid(self, s: str) -> bool:
        mp = {'(': ')', '[': ']', '{': '}'}
        stack = []

        for c in s: 
            if c in mp.keys(): 
                stack.append(c)
            else: 
                if stack and c == mp[stack[-1]]:
                    stack.pop() 
                else:
                    return False
                

        return True if not stack else False
