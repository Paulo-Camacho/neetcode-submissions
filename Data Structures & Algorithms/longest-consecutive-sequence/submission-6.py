class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        # valid sequences
        sequences = []
        nums = set(nums)
        for num in nums:
            if num - 1 not in nums:
                sequences.append(num)
        # print(work)
        # so now that i have a valid sequence array i can iterate through nums and have a counter
        nums = sorted(nums)
        # print(nums)
        count = 0
        for i in range(len(sequences)):
            counter = 0
            for num in nums:
                if num == sequences[i] + 1:
                    counter += 1
                    sequences[i] = num
                    count = max(counter, count)

        return count + 1


