class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        m=list(s)
        n=list(t)
        f={}
        g={}
        l=len(s)
        for i in m:
            f[i]=f.get(i,0)+1
        for o in n:
            g[o]=g.get(o,0)+1
        return f==g
       
        