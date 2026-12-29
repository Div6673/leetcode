class Solution:
    def function(self, nums: list[int], minhours: int)-> int:
        painters =0
        hours=0
        for i in nums:
            if hours+i<=minhours:
                hours+=i
            else:
                hours=i
                painters+=1
        if hours>0:
            painters+=1
        return painters
    def splitArray(self, nums: list[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)
        while low<=high:
            mid = (low+high)//2
            if self.function(nums,mid)>k:
                low=mid+1
            else:
                high = mid-1
        return low
        