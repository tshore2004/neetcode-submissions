class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out = []
        subset = []
        def dfs(start: int, current_sum: int, path: [int]):
            if current_sum == target:
                out.append(subset[:])
                return
            for i in range(start, len(path)):
                if current_sum < target:
                    subset.append(path[i])
                    current_sum += path[i]
                elif current_sum > target:
                    return
                dfs(i, current_sum, path)
                tmp = subset.pop()
                current_sum -= path[i]
        dfs(0, 0, nums)
        return out