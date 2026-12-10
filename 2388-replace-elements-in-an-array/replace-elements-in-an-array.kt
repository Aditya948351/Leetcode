class Solution {
    fun arrayChange(nums: IntArray, operations: Array<IntArray>): IntArray {

        val pos = HashMap<Int, Int>(nums.size * 2)
        for (i in nums.indices) {
            pos[nums[i]] = i
        }

        for (op in operations) {
            val oldVal = op[0]
            val newVal = op[1]
            val index = pos.remove(oldVal) ?: continue
            
            nums[index] = newVal
            pos[newVal] = index
        }
        return nums
        
    }
}