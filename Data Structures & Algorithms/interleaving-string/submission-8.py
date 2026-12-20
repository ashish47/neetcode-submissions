class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        dp = {}
        def backtrack(i, j, k):
            if i == len(s1) and j == len(s2) and k == len(s3):
                return True
            if (i, j) in dp:
                return dp[(i, j)]
            val = False
            if i != len(s1) and s1[i] == s3[k]:
                if backtrack(i + 1, j, k + 1):
                    val = True
            if j != len(s2) and s2[j] == s3[k]:
                if backtrack(i, j + 1, k + 1):
                    val = True
            dp[(i, j)] = val
            return val
            
        return backtrack(0, 0, 0)