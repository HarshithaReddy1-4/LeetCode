class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        i = 0
        while i < len(s):
            curr = ord(s[i])
            if stack and (ord(stack[-1]) == curr + 1 or ord(stack[-1]) == curr - 1 or (stack[-1] == 'z' and s[i] == 'a') or (stack[-1] == 'a' and s[i] == 'z')):
                    stack.pop()
            else:
                stack.append(s[i])
            i += 1

        return ''.join(stack)
