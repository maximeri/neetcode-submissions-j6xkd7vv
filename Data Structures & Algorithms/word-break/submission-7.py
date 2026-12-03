class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        memo = {} 
        # dp[i] 指的是「從 index i 到結尾的整段 substring s[i:] 能不能切完」，值是 True / False。
        # def dfs(i):
        #     if i in memo:
        #         return memo[i]

        #     if i == n:
        #         memo[i] = True
        #         return memo[i]

        #     for w in wordDict:
        #         if s[i:i+len(w)] == w:
        #             if dfs(i+len(w)):
        #                 memo[i] = dfs(i+len(w))
        #                 return memo[i]

        #     memo[i] = False
        #     return memo[i]
        
        # return dfs(0)

        dp = [False] * (n + 1)
        dp[n] = True # base case

        for i in range(n-1, -1, -1):
            for w in wordDict:
                if s[i:i+len(w)] == w and dp[i+len(w)]:
                    dp[i] = True
                    break


        return dp[0]


