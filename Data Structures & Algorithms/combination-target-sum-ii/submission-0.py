class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        out = []
        subset = []
        candidates.sort()
        def dfs (start, currSum, path):

            if currSum == target:
                out.append(subset[:])
                return
            elif currSum > target:
                return
            for i in range(start, len(path)):
                if i > start and path[i] == path[i-1]:
                    continue
                if currSum +path[i]>target:
                    break
                if currSum<target:
                    subset.append(path[i])
                    currSum += path[i]

                if currSum<=target:
                    dfs(i+1, currSum, path)
                subset.pop()
                currSum -= path[i]
        dfs(0,0, candidates)
        return out                