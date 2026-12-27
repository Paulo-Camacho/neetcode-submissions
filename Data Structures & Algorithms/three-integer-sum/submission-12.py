class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       # the answer is a list of list that hold 3 members 
        # print(nums)
        nums.sort()
        # print(nums)
        answer = []
        for i in range(len(nums)):
            num = nums[i]
            left = i + 1
            right = len(nums) - 1
            basket = []
            while left < right:
                if nums[left] + nums[right] + num == 0: # success
                    basket.append(nums[left])
                    basket.append(nums[right])
                    basket.append(num)
                    if basket not in answer:
                        answer.append(basket)
                        basket = []
                        left += 1
                        right -= 1
                        continue
                    else:
                        basket = []
                if nums[left] + nums[right] + num > 0:
                    right -= 1
                else:
                    left += 1
        return answer
