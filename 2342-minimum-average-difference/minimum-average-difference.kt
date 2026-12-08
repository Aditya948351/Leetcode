class Solution {
    fun minimumAverageDifference(nums: IntArray): Int {

        val n = nums.size
        var totalSum = 0L

        for(num in nums) {
            totalSum += num
        }

        
        var leftSum = 0L
        var minDiff = Long.MAX_VALUE
        var bestIndex = 0

        for (i in 0 until n) {

            leftSum += nums[i]

            val rightSum = totalSum - leftSum
            val leftAvg = leftSum / (i + 1)
            val rightCount = n - i - 1
            val rightAvg = if (rightCount == 0) 0L else rightSum / rightCount
            val diff = abs(leftAvg - rightAvg)

            if (diff < minDiff) {
                minDiff = diff
                bestIndex = i
            }
        }
        return bestIndex
    }
}