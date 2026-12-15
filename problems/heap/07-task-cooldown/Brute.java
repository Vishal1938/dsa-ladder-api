import java.util.*;

class Solution {
    public int leastIntervals(char[] tasks, int n) {
        int[] count = new int[26];
        int[] readyAt = new int[26];                             // the first minute each kind may run again
        int left = tasks.length;
        for (char task : tasks) count[task - 'A']++;
        int minute = 0;
        while (left > 0) {                                       // walk the clock one minute at a time
            minute++;
            int pick = -1;
            for (int kind = 0; kind < 26; kind++) {
                if (count[kind] == 0 || readyAt[kind] > minute) continue;
                if (pick < 0 || count[kind] > count[pick]) pick = kind;
            }
            if (pick < 0) continue;                              // nothing may run: stand idle
            count[pick]--;
            readyAt[pick] = minute + n + 1;
            left--;
        }
        return minute;
    }
}
