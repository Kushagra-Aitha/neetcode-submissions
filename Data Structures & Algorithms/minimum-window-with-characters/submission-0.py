class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tMap={} #fixed
        sMap={} #dynamic
        result=""

        for char in t:
            tMap[char]=1+tMap.get(char,0)
        have=0
        need=len(tMap)
        
        l=0
        for r in range(len(s)):
            sMap[s[r]]=1+sMap.get(s[r],0)
            if s[r] in tMap and sMap[s[r]]==tMap[s[r]]:
                have+=1
            while have==need:
                if not result or (r-l+1)<len(result):
                    result=s[l:r+1]
                sMap[s[l]]-=1
                if s[l] in tMap and sMap[s[l]]<tMap[s[l]]:
                    have-=1
                l+=1
        return result
            
        