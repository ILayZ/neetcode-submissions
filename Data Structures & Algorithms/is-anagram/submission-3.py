class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_len = {}
        t_len = {}
        for i, j in zip(s, t):
            if i in s_len:
                s_len[i] += 1
            else:
                s_len[i] = 1
            if j in t_len:
                t_len[j] += 1
            else:
                t_len[j] = 1
        for k, v in s_len.items():
            if k not in t_len:
                return False
            if v != t_len[k]:
                return False
        return True