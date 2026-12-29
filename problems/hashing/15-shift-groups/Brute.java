import java.util.*;

class Solution {
    public List<List<String>> groupShifted(String[] words) {
        List<List<String>> groups = new ArrayList<>();
        for (String w : words) {
            boolean placed = false;
            for (List<String> g : groups)                        // try this word against every group so far
                if (shiftOf(g.get(0), w)) {
                    g.add(w);
                    placed = true;
                    break;
                }
            if (!placed) {
                List<String> g = new ArrayList<>();
                g.add(w);
                groups.add(g);
            }
        }
        return groups;
    }

    private boolean shiftOf(String a, String b) {
        if (a.length() != b.length()) return false;
        for (int by = 0; by < 26; by++) {                        // simply try all twenty-six shifts
            boolean all = true;
            for (int i = 0; i < a.length() && all; i++)
                if ((a.charAt(i) - 'a' + by) % 26 != b.charAt(i) - 'a') all = false;
            if (all) return true;
        }
        return false;
    }
}
