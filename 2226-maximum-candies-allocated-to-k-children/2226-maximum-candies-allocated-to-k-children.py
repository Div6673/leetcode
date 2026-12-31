class Solution:
    def function(self, candies: list[int],mid: int,k: int) -> int:
        check =0
        first = 0
        for i in reversed(candies):
            
            check+=(i//mid)
            if check==k:
                break
        return check
           
            
    def maximumCandies(self, candies: list[int], k: int) -> int:
        if sum(candies)<k:
            return 0
        low = 1
        high = sum(candies)//k
        while low<=high:
            mid = (low+high)//2
            if self.function(candies,mid,k)>=k:
                low = mid+1
            else:
                high = mid-1
        return high
        