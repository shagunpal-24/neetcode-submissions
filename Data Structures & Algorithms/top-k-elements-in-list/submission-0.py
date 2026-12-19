
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Step 1: Count frequency
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        # Step 2: Create buckets
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]

        # Step 3: Group numbers by frequency
        for num, freq in count.items():
            buckets[freq].append(num)

        # Step 4: Collect k most frequent numbers
        result = []

        for i in range(n, 0, -1):
            result.extend(buckets[i])

            if len(result) >= k:
                return result[:k]

        return result
