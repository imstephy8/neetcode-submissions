class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        self.s = s
        self.t = t
        
        if len(s) != len(t):
            return False

        for c in self.s:
            if s.count(c) != t.count(c):
                return False
        return True