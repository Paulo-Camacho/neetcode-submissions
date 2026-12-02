class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       # i am assuming that i am using prefix and MAYBE postfix as well 

        P = [nums[0]]
        S = [1] * len(nums) 
        S[-1] = nums[-1]
        # making prefix product
        for i in range(1, len(nums)):
            new_value = P[-1] * nums[i]
            P.append(new_value)
        # making suffix product
        for i in range(len(nums) - 2, -1, -1):
            S[i] = S[i + 1] * nums[i] 
        # print(f'P{P}')
        # print(f'S{S}')

        # computing the resulting answer array
        answer = []
        left = 1
        right = 1
        for i in range(len(nums)):
            # left compute 
            if (i > 0):
                left = P[i - 1]
            if (i < len(nums) - 1):
                right = S[i + 1]
            else:
                right = 1
            # print(f'i:{i} left:{left} right:{right}') 
            product_answer = left * right
            answer.append(product_answer)
        # print(answer)
        return answer


            



