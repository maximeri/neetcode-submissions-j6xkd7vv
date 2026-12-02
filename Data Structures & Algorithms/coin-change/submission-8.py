class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        memo = {} # (i, rem) : 用 coins[i:] 湊出 rem 最少還要幾枚
        def dfs(i, rem):
            if (i, rem) in memo:
                return memo[(i, rem)]

            # 還需要幾枚湊出 0
            if rem == 0:
                return 0

            if i >= n or rem < 0:
                return float("inf")

            memo[(i, rem)] = min(1 + dfs(i, rem - coins[i]), dfs(i+1, rem))

            return memo[(i, rem)]
        
        res = dfs(0, amount)

        return res if res != float("inf") else -1