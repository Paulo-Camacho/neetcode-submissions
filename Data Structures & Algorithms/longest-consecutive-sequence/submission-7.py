class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h = set(nums)
        sequence = []
        if len(nums) == 0:
            return 0

        for num in h:
            if num - 1 not in h:
                sequence.append(num)
        # print(sequence)

        count = 0
        nums = sorted(nums)
        for i in range(len(sequence)):
            counter = 0
            for num in nums:
                if num == sequence[i] + 1:
                    sequence[i] = num
                    counter += 1
                    count = max(counter, count)
                # print(f'sequence{sequence[i]} num{num} count{count} counter{counter}')
        return count + 1







