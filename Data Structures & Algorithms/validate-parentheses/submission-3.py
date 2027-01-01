class Solution:
    def isValid(self, s: str) -> bool:
        bracMap={"}":"{","]":"[",")":"("}
        stack=[]
        for char in s:
            if stack:
                if char in bracMap and stack[-1]==bracMap[char]:
                    stack.pop()
                else:
                    stack.append(char)
            else:
                stack.append(char)
            
        
        return not stack
        