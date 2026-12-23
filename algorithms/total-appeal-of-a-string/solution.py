class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        # Track the last index each character ('a'-'z') was seen
        last_seen = [-1] * 26
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            # Add the number of substrings ending at i where ch is a new distinct char
            curr += i - last_seen[idx]
            # Update the last seen index for ch
            last_seen[idx] = i
            # Accumulate into the final answer
            total += curr

        return total
        