class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sChars, tChars={},{}

        for c in s:
            if c in sChars:
                sChars[c]+=1
            else:
                sChars[c]=1;

        for c in t:
            if c in tChars:
                tChars[c]+=1
            else:
                tChars[c]=1;
        
        if len(sChars) != len(tChars):
            return False;

        for c, count in sChars.items():
            if c not in tChars:
                return False

            if tChars[c] != count:
                return False
        
        return True
                
        