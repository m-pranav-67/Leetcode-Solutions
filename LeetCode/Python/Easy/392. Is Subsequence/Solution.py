class Solution(object):
    def isSubsequence(self, s, t):
        from itertools import combinations
        n=len(t)
        m = len(s)
        for ind in combinations(range(n),m):
            sub = ""
            for i in ind:
                sub = sub +t[i]
            if sub == s:
                return True
        return False