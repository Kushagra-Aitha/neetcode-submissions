class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result=set()
        maxLength=0
        l,r=0,0
        while r<len(s):
            while s[r] in result:
                result.remove(s[l])
                l+=1
            result.add(s[r])
            r+=1
            maxLength=max(maxLength, len(result))
        return maxLength

        