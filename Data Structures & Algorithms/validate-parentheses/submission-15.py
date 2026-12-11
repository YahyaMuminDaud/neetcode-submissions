class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for val in s:

            if val == "[" or val == "{" or val == "(":

                stack.append(val)
            
            if val == "}":

                if len(stack) > 0 and stack[-1] == "{":
                    stack.pop(-1)
                else:
                    return False
            if val == "]":

                if len(stack) > 0 and stack[-1] == "[":
                    stack.pop(-1)
                else:
                    return False
            if val == ")":

                if len(stack) > 0 and stack[-1] == "(":
                    stack.pop(-1)
                else:
                    return False
        
        if len(stack) > 0:
            return False

        return True