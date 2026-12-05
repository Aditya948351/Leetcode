class Solution {
    fun resultingString(s: String): String {
        val stack = StringBuilder()

        for (ch in s) {
            if (stack.isNotEmpty() && isConsecutive(stack.last(), ch)) {
                stack.deleteCharAt(stack.length - 1)
            } else {
                stack.append(ch)
            }
        }

        return stack.toString()
    }

    private fun isConsecutive(a: Char, b: Char): Boolean {
        val diff = kotlin.math.abs(a - b)
        return diff == 1 || diff == 25
    }
}