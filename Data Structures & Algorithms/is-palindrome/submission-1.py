class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s.replace(" ","")
        i=0
        j=len(s)-1
        while i<=j:
            if s[i]!=s[j] and s[i].isalnum() and s[j].isalnum():
                return False
            elif s[i].isalnum()==False and s[j].isalnum():
                i+=1
            elif s[i].isalnum() and s[j].isalnum()==False:
                j-=1
            else:
                i+=1
                j-=1
            
        return True