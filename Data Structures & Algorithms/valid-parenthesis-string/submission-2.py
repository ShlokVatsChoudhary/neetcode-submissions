class Solution:
    def checkValidString(self, s: str) -> bool:
        balance = 0
        credit = 0
        for char in s:
            if char == '(':
                balance += 1
            elif char == '*':
                credit += 1
            else:
                balance -= 1
                
            if balance < 0:
                if credit > 0:
                    credit -= 1
                    balance += 1
                else:
                    return False
        balance = 0
        credit = 0
        for char in s[::-1]:
            if char == ')':
                balance += 1
            elif char == '*':
                credit += 1
            else:
                balance -= 1
                
            if balance < 0:
                if credit > 0:
                    credit -= 1
                    balance += 1
                else:
                    return False

        return True
