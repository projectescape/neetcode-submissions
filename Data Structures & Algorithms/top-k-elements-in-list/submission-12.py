class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = collections.defaultdict(int)

        for num in nums:
            count_map[num]+=1

        ans = []

        heap = []
        for num, freq in count_map.items():
            heapq.heappush(heap, (-freq, num))

        for i in range(k):
            freq, num = heapq.heappop(heap)
            ans.append(num)

        return ans

        