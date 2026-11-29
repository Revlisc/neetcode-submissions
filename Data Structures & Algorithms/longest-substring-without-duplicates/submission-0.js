class Solution {
    /**
     * @param {string} s
     * @return {number}
     */
    lengthOfLongestSubstring(s) {
        let longest = 0
        let left = 0
        let seen = new Set()

        for (let i = 0; i < s.length; i++) {
            if (!seen.has(s[i])) {
                seen.add(s[i])
                longest = Math.max(longest, i - left + 1)
            } else {
                while (seen.has(s[i])) {
                    seen.delete(s[left])
                    left++
                }
                seen.add(s[i])
            }
        }
        return longest
    }
}
