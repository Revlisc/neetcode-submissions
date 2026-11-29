class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        if not s:
            return False
        for c in s:
            if c == "(" or c == "[" or c == "{":
                stack.append(c)
            elif not s:
                return False
            elif c == ")":
                if len(stack) == 0:
                    return False
                temp = stack.pop()
                if temp != "(":
                    return False
            elif c == "}":
                if len(stack) == 0:
                    return False
                temp = stack.pop()
                if temp != "{":
                    return False
            elif c == "]":
                if len(stack) == 0:
                    return False
                temp = stack.pop()
                if temp != "[":
                    return False
        return len(stack) == 0
