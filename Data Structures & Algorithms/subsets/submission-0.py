class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        start = 0
        out = []
        subset = []
        def dfs(start: int, path: List[int]):
            out.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i+1, path)
                path.pop()

        dfs(0, [])

        return out
