class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len=0
        curr=0
        i=0
        j=0
        chars=set()
        while j<=len(s)-1:
            if s[j] not in chars:
                curr+=1
                chars.add(s[j])
                max_len=max(max_len,curr)
                j+=1
            else:
                curr-=1
                chars.remove(s[i])
                i+=1
            
       
        return max_len
        
        