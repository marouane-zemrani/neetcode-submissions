class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        dict={')':'(',']':'[','}':'{'}
        for e in s:
            if e in dict:
                if not stack:
                    return False
                elif stack.pop() != dict[e]:
                    return False
            else:
                stack.append(e)
        return stack == []