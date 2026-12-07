class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        
        stack=[]
        for i in s:
            if i=="[" or i=="(" or i=="{":
                stack.append(i)
            elif len(stack)!=0 and ((i=="]" and stack[-1]=="[") or (i==")" and stack[-1]=="(") or (i=="}" and stack[-1]=="{")):
                stack.pop()
            else:
                return False
        return len(stack)==0
        