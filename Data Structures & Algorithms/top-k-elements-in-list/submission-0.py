class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) +1 
        i=0
        out = []
        for i in range(k):
            out.append(max(freq, key=freq.get))
            freq.pop(max(freq, key=freq.get))

        return out

        