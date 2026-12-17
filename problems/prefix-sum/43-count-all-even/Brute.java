import java.util.*;

class Solution {
    public long countAllEven(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {               // count all ten letters of every stretch again
            int[] tally = new int[10];
            for (int j = i; j < s.length(); j++) {
                tally[s.charAt(j) - 'a']++;
                boolean balanced = true;
                for (int t : tally) if (t % 2 != 0) balanced = false;
                if (balanced) count++;
            }
        }
        return count;
    }
}
