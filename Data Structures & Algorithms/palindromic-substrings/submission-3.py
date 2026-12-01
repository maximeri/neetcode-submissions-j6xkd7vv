class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def helper(l, r):
            nonlocal count
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
                count += 1

        for i in range(len(s)):
            helper(i, i+1)
            helper(i, i)
        
        return count
