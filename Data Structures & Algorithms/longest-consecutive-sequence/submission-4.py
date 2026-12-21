class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h = set(nums)
        work = []
        if len(nums) == 0:
            return 0
        for num in h:
            if num - 1 not in h:
                work.append(num)
        # now that i have n amount of valid sequence starts how do i grow them?
        counter = 0
        nums = sorted(nums)
        for i in range(len(work)):
            check = work[i]
            count = 0
            for j in range(len(nums)):
                if nums[j] == check + 1:
                    check = nums[j]  
                    count += 1
                    counter = max(count, counter)
                # print(f'work[i] {work[i]} count {count} check {check}')
        return (counter + 1)
