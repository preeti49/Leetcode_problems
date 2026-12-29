class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        # prereq[v] holds a bitmask of all nodes u that must come before v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
        
        total_states = 1 << n
        dp = [-1] * total_states
        dp[0] = 0
        
        # Precompute bit counts for positions (faster in Python 2/3)
        full_mask = total_states - 1
        
        for mask in range(total_states):
            curr_profit = dp[mask]
            if curr_profit == -1:
                continue
            
            # 1-based position for the next node to be placed
            pos = bin(mask).count('1') + 1
            
            # Iterate only over nodes NOT yet in mask
            rem = full_mask ^ mask
            while rem:
                lowbit = rem & -rem
                v = lowbit.bit_length() - 1
                rem ^= lowbit
                
                # If all prerequisites of v are already processed
                if (mask & prereq[v]) == prereq[v]:
                    new_mask = mask | lowbit
                    new_profit = curr_profit + score[v] * pos
                    if new_profit > dp[new_mask]:
                        dp[new_mask] = new_profit
                        
        return dp[full_mask]
        