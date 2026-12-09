class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        counts = set()

        for num in nums:
            if num == 1:
                count += 1
            else:
                counts.add(count)
                count = 0
        counts.add(count)
        return max(counts)