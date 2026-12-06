class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d={}
        max_freq=0
        max_len=0
        i=0
        for j in range(len(s)):
            if s[j] not in d:
                d[s[j]]=1
            else:
                d[s[j]]+=1
            max_freq = max(max_freq, d[s[j]])
            
            if j-i+1-max_freq>k:
                d[s[i]]-=1
                i+=1
            max_len=max(max_len,j-i+1)

        return max_len




        
