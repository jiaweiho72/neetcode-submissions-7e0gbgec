class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """
        19 Dec 2026
        - not normal math order -> polish order
            - when see operator, apply on previous two operands
        
        idea
        - stack 

        mistakes:
        - isdigit checks only if signed
            need to add a .lstrip("-")
        - division needs to truncate to zero
            // rounds down to negative infinity
            int(/) truncates to zero
        """

        n = len(tokens)
        stack = []

        for i in range(n):
            token = tokens[i]

            if token.lstrip("-").isdigit():
                stack.append(int(token))
            else:
                right = stack.pop()
                left = stack.pop()

                if token == "+":
                    stack.append(left + right)
                elif token == "-":
                    stack.append(left - right)
                elif token == "*":
                    stack.append(left * right)
                elif token == "/":
                    stack.append(int(left / right))
                

        return stack[0]







        """
        4 apr 2026
        notes
        - return the evaluation
        - division truncates to zero -> int(/)

        idea: reverse polish notation
        - from left to right
        - numbers push to a stack
        - if meet an operator, pop out last two numbers and evaluate
        - then push result back to stack

        * note the order or pop is opposite to the order you want

        10min first try
        """

        stack: List[int] = []
        for token in tokens:
            if token == '+':
                right = stack.pop()
                left = stack.pop()
                stack.append(left + right)
                
            elif token == '-':
                right = stack.pop()
                left = stack.pop()
                stack.append(left - right)

            elif token == '*':
                right = stack.pop()
                left = stack.pop()
                stack.append(left * right)

            elif token == '/':
                right = stack.pop()
                left = stack.pop()
                stack.append(int(left / right))

            else:
                stack.append(int(token))

        return stack[0]

