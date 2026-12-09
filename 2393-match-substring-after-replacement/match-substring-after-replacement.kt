class Solution {
    fun matchReplacement(s: String, sub: String, mappings: Array<CharArray>): Boolean {

        val allowed = Array(128) { 
            BooleanArray(128) 
            }
        for (i in 0 until 128) {
            allowed[i][i] = true
        }
        for (pair in mappings) {
            val oldChar = pair[0].code
            val newChar = pair[1].code

            if (oldChar < 128 && newChar < 128) {
                allowed[oldChar][newChar] = true
            }

        }
        val n = s.length
        val m = sub.length

        if (m > n) return false

        for (start in 0..(n - m)) {
            var matched = true

            for (j in 0 until m) {
                val subCode = sub[j].code
                val sCode = s[start + j].code
                if (!allowed[subCode][sCode]) {
                    matched = false
                    break
                }
            }
            if (matched) return true
        }
        return false
        
    }
}