class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific, atlantic = set(), set()
        answer = []

        def dfs(i, j, seen, prev):
            if i < 0 or i >= rows or j < 0 or j >= cols or heights[i][j] < prev or (i, j) in seen:
                return
            seen.add((i, j))
            dfs(i + 1, j, seen, heights[i][j])
            dfs(i - 1, j, seen, heights[i][j])
            dfs(i, j + 1, seen, heights[i][j])
            dfs(i, j - 1, seen, heights[i][j])
            
        
        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows-1][c])

        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols-1])
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific and (r,c) in atlantic:
                    answer.append([r, c])
        return answer