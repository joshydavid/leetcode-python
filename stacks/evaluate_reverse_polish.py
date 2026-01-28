class Solution:
    def evalRPN(self, tokens):
        operators = "+-*/"
        stack = []

        for token in tokens:
            if token not in operators:
                # digit
                stack.append(int(token))
            else:
                if len(stack) > 1:
                    second_num, first_num = stack.pop(), stack.pop()
                    calculation = self._calculate(second_num, first_num, token)
                    stack.append(calculation)

        return stack.pop()

        # Time Complexity: O(n)
        # Space Complexity: O(n)

    def _calculate(self, second, first, op):
        if op == "+":
            return first + second
        elif op == "-":
            return first - second
        elif op == "*":
            return first * second
        else:
            return int(first / second)
