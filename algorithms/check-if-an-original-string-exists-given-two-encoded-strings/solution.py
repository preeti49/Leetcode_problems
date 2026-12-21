class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)

        def digit_values(s, idx):
            # Collect all valid numeric interpretations of the consecutive digit run starting at idx
            vals = set()
            k = idx
            while k < len(s) and s[k].isdigit():
                k += 1
            run = s[idx:k]
            length = len(run)

            if length >= 1:
                vals.add(int(run))
            if length == 2:
                vals.add(int(run[0]) + int(run[1]))
            if length == 3:
                a, b, c = int(run[0]), int(run[1]), int(run[2])
                vals.add(a + b + c)
                vals.add(int(run[:2]) + c)
                vals.add(a + int(run[1:]))

            return vals, k

        visited = set()

        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            state = (i, j, diff)
            if state in visited:
                return False

            # 1. Resolve pending wildcards from s1 (diff > 0 -> s2 must advance)
            if diff > 0 and j < m:
                if s2[j].isdigit():
                    vals, nxt = digit_values(s2, j)
                    for v in vals:
                        if dfs(i, nxt, diff - v):
                            return True
                else:
                    if dfs(i, j + 1, diff - 1):
                        return True

            # 2. Resolve pending wildcards from s2 (diff < 0 -> s1 must advance)
            elif diff < 0 and i < n:
                if s1[i].isdigit():
                    vals, nxt = digit_values(s1, i)
                    for v in vals:
                        if dfs(nxt, j, diff + v):
                            return True
                else:
                    if dfs(i + 1, j, diff + 1):
                        return True

            # 3. Aligned (diff == 0)
            elif diff == 0:
                if i < n and j < m and s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                        return True
                else:
                    if i < n and s1[i].isdigit():
                        vals, nxt = digit_values(s1, i)
                        for v in vals:
                            if dfs(nxt, j, v):
                                return True
                    if j < m and s2[j].isdigit():
                        vals, nxt = digit_values(s2, j)
                        for v in vals:
                            if dfs(i, nxt, -v):
                                return True

            visited.add(state)
            return False

        return dfs(0, 0, 0)