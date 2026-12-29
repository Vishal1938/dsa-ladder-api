import java.util.*;

class Solution {
    public int maxFed(int[] appetite, int[] portions) {
        Arrays.sort(appetite);
        boolean[] used = new boolean[portions.length];
        int fed = 0;
        for (int want : appetite) {                              // rescan the whole tray for every child
            int pick = -1;
            for (int j = 0; j < portions.length; j++)
                if (!used[j] && portions[j] >= want && (pick < 0 || portions[j] < portions[pick])) pick = j;
            if (pick >= 0) {
                used[pick] = true;
                fed++;
            }
        }
        return fed;
    }
}
