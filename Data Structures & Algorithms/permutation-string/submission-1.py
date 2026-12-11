class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool: 
        d1={}
        for i in range(len(s1)):
            if s1[i] not in d1:
                d1[s1[i]]=1
            else:
                d1[s1[i]]+=1
        for i in range(0,len(s2)-len(s1)+1):
            d2={}
            for j in range(i,i+len(s1)):
                if s2[j] not in d2:
                    d2[s2[j]]=1
                else:
                    d2[s2[j]]+=1
            if d1==d2:
                return True
        return False
            