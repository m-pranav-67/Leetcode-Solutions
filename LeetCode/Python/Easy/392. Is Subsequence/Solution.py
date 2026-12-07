class Solution(object):
    def isSubsequence(self, s, t):
        from itertools import combinations
        n = len(t)
        for ind in combinations(range(n),len(s)):
            sub=""
            for i in ind:
                sub +=t[i]
            if sub == s:
                return True
        return False