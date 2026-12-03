class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        memo = {} # i : True/False
        # i = index of s
        def dfs(i):
            if i in memo:
                return memo[i]
                
            if i == n:
                memo[i] = True
                return memo[i]

            for w in wordDict:
                if s[i:i+len(w)] == w:
                    if dfs(i+len(w)):
                        memo[i] = dfs(i+len(w))
                        return memo[i]

            memo[i] = False
            return memo[i]
        
        return dfs(0)


