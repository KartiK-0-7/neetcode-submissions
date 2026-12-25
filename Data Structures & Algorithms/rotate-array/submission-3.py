class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n= len(nums)
        k=k%n
        def rotate(left:int ,right:int):
            while left<right:
                temp=nums[left]
                nums[left]=nums[right]
                nums[right]=temp
                left+=1
                right-=1
        
        rotate(0,len(nums)-1)
        rotate(0,k-1)
        rotate(k,len(nums)-1)

        