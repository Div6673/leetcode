class Solution:
    def days(self, weights: list[int], capacity: int) -> int:
        days = 0
        temp = 0
        for i in weights:
            temp+=i
            if temp==capacity:
                days+=1
                temp=0
            elif temp>capacity:
                days+=1
                temp=i
        if temp>0:
            days+=1
        return days
            


    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)

        while low<=high:
            mid = (low+high)//2
            
            if self.days(weights,mid)>days:
                low = mid+1
            else:
                high = mid-1

        return low


        