class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        f={}
        g={}
        l=len(s)
        for i in s:
            f[i]=f.get(i,0)+1
        for o in t:
            g[o]=g.get(o,0)+1
        return f==g
       
        