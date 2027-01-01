class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for e in s :
            if e in ["[", "(", "{"] :
                stack.append(e)
            elif e == "]" and len(stack) > 0 and stack[-1] == "[" :
                stack.pop()
            elif e == ")" and len(stack) > 0 and stack[-1] == "(" :
                stack.pop()
            elif e == "}" and len(stack) > 0 and stack[-1] == "{" :
                stack.pop()
            else :
                return False
        return len(stack) == 0