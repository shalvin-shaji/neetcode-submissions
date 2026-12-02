class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup_nums = set(nums)
        max_length = 0
        for num in nums:
            if num-1 not in lookup_nums:
                # The current number is the beginning of the sequence
                length = 1
                while num + length in lookup_nums:
                    length += 1
                max_length = max([length, max_length])
        return max_length