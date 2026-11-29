class Solution {
    /**
     * @param {number[][]} heights
     * @return {number[][]}
     */
    pacificAtlantic(heights) {
        let pacific = new Set()
        let atlantic = new Set()
        let rows = heights.length
        let cols = heights[0].length
        let ans = []

        let dfs = function(r,c, water, prev) {
            if (r === rows || c === cols || r < 0 || c < 0 || heights[r][c] < prev || water.has(`${r},${c}`)) {
                return
            }
            water.add(`${r},${c}`)
            dfs(r+1, c, water, heights[r][c])
            dfs(r-1, c, water, heights[r][c])
            dfs(r, c+1, water, heights[r][c])
            dfs(r, c-1, water, heights[r][c])
        }

        for (let i = 0; i < rows; i++) {
            dfs(i, 0, pacific, heights[i][0])
            dfs(i, cols-1, atlantic, heights[i][cols-1])
        }
        for (let i = 0; i < cols; i++) {
            dfs(0, i, pacific, heights[0][i])
            dfs(rows-1, i, atlantic, heights[rows-1][i])
        }

        for (let i = 0; i < rows; i++) {
            for (let j = 0; j < cols; j++) {
                if (pacific.has(`${i},${j}`) && atlantic.has(`${i},${j}`)) {
                    ans.push([i, j])
                }
            }
        }
        return ans
    }
}
