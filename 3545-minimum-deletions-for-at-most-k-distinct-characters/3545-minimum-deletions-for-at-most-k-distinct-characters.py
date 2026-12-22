class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = Counter(s)
        total = len(mp)
        if total <= k:
            return 0
            
        pq = []
        for ky, v in mp.items():
            heapq.heappush(pq, v)
            
        ans = 0
        for _ in range(total - k):
            ans += heapq.heappop(pq)
            
        return ans
