
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [0] * (n + 1)
        right = [0] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                left[i + 1] = m + 1
            else:
                j += 1
                left[i + 1] = j

        if left[n] <= m:
            return True

        j = m - 1
        right[n] = m

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            right[i] = j
            if j >= 0:
                j -= 1

        for i in range(n):
            if left[i] < right[i + 1]:
                return True

        return False
