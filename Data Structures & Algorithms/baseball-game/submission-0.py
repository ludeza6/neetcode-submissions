class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        stack = []

        for i in range(len(operations)):
            try:
                num = int(operations[i])
                stack.append(num)

            except:
                if operations[i] == "+":
                    stack.append(stack[-1] + stack[-2])
                elif operations[i] == "D":
                    stack.append(stack[-1] * 2)
                elif operations[i] == "C":
                    del stack[-1]
        
        return sum(stack)
