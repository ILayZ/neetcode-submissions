class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_len = {}
        t_len = {}
        for i, j in zip(s, t):
            s_len[i] = 1 + s_len.get(i, 0)
            t_len[j] = 1 + t_len.get(j, 0)

        for k, v in s_len.items():
            if k not in t_len:
                return False
            if v != t_len[k]:
                return False
        return True