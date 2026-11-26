class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        temp = []


        def backtrack():
            if len(temp) == len(nums):
                res.append(temp[:])
                return

            for end in range(len(nums)):

                if nums[end] in temp:
                    continue

                temp.append(nums[end])
                backtrack()
                temp.pop()
                


        backtrack()

        return res