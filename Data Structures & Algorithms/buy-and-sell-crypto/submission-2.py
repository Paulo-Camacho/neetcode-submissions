class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        if len(prices) == 1:
            return 0
        low = prices[0]
        sells = []
        for num in prices:
            if num < low:
                low = num
            trans = num - low 
            sells.append(trans)
        #     print(f'low:{low} num:{num} trans:{trans}')
        # print(sells)
        return max(sells)
        
            
            
            