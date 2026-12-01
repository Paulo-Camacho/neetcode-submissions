class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # return the k most frequent 
        # immediately my brain goes to a hashmap that will hold the frequency of given chars that show up 

       # answer are always unique...
       # let's make the freq hasmap here
        
        freq = {}
        answer = []
        for i in range(len(nums)):   
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1
        # print(freq)
        # now that i have the freq values i can start from the end and add to a list k amount of times
        sorted_dic = { k : v for k, v in sorted(freq.items(), key=lambda x : x[1], reverse=True)} 
        # print(sorted_dic)
        
        check = 0 
        for num in sorted_dic:
            if check < k:
                check += 1
                answer.append(num)
        return answer

            
