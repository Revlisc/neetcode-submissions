class Solution {
    /**
     * @param {number[]} heights
     * @return {number}
     */
    maxArea(heights) {
        let most = 0
        let r = heights.length - 1
        let l = 0

        while (l < r) {
            let h = Math.min(heights[l], heights[r])
            let w = r - l
            let area = h * w
            if (area > most) {
                most = area
            } else if (heights[l] < heights[r]) {
                l++
            } else {
                r--
            }
        }
        return most
    }
}
