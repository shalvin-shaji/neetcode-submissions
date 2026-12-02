
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        if len(s) < 2:
            return False
        stack.append(s[0])
        for char in s[1:]:
            if not stack:
                stack.append(char)
                continue
            last_char = stack.pop()
            if (char == ')' and last_char == '(') or (char == '}' and last_char == '{') or (char == ']' and last_char == '['):
                continue
            else:
                stack.append(last_char)
                stack.append(char)
        if stack:
            return False
        return True


        