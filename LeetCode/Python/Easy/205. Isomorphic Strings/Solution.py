class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s_t = {}
        map_t_s = {}

        for i in range(len(s)):
            ch1 = s[i]
            ch2 = t[i]

            if ch1 in map_s_t:
                if map_s_t[ch1] != ch2:
                    return False
            else:
                map_s_t[ch1] = ch2

            if ch2 in map_t_s:
                if map_t_s[ch2] != ch1:
                    return False
            else:
                map_t_s[ch2] = ch1

        return True