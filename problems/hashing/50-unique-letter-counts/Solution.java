import java.util.*;

class Solution {
    public int minDeletions(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        Integer[] order = new Integer[26];
        for (int c = 0; c < 26; c++) order[c] = count[c];
        Arrays.sort(order, Comparator.reverseOrder());           // spend the biggest counts first
        Set<Integer> taken = new HashSet<>();
        int moves = 0;
        for (int times : order)
            while (times > 0 && !taken.add(times)) {             // this count is claimed: rub one more out
                times--;
                moves++;
            }
        return moves;
    }
}
