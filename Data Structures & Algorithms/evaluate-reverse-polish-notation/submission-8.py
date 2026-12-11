class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for val in tokens:

            if val == "+":
                a = stack.pop(-1)
                b = stack.pop(-1)
                c = int(a) + int(b)
                stack.append(str(c))
            elif val == "*":
                a = stack.pop(-1)
                b = stack.pop(-1)
                c = int(b) * int(a)
                stack.append(str(c))
            elif val == "-":
                a = stack.pop(-1)
                b = stack.pop(-1)
                c = int(b) - int(a)
                stack.append(str(c))
            elif val == "/":
                a = stack.pop(-1)
                b = stack.pop(-1)
                c = int(b) / int(a)
                stack.append(str(int(c)))
            else:
                stack.append(val)
        
        return int(stack[0])