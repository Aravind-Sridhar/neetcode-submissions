import operator
OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,  # Use operator.floordiv for integer division (//)
    "^": operator.pow,
}

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for item in tokens:
            if item in OPERATIONS:
                last = int(stack.pop())
                last_but_one = int(stack.pop())

                stack.append(OPERATIONS[item](last_but_one, last))
            else:
                stack.append(item)


        return int(stack[-1])