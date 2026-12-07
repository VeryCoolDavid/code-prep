class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for n in tokens:
            if n == '+':
                stack.append(stack.pop() + stack.pop())
            elif n == '-':
                ## [10,7] a=7,b=10
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
            elif n == '*':
                a = stack.pop()
                b = stack.pop()
                stack.append(a * b)
            elif n == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b/a))
            else:
                stack.append(int(n))
        return stack[-1]