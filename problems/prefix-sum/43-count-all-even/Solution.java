import java.util.*;

class Solution {
    public long countAllEven(String s) {
        long[] seen = new long[1024];                        // ten letters, so 1024 possible parity masks
        seen[0] = 1;
        int mask = 0;
        long count = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            count += seen[mask];                             // every earlier equal mask closes a balanced stretch
            seen[mask]++;
        }
        return count;
    }
}
