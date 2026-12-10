import java.util.*;

class Solution {
    public int[] daysUntilWarmer(int[] temps) {
        int[] wait = new int[temps.length];
        int[] waiting = new int[temps.length];
        int size = 0;
        for (int i = 0; i < temps.length; i++) {
            while (size > 0 && temps[waiting[size - 1]] < temps[i]) {
                int day = waiting[--size];
                wait[day] = i - day;
            }
            waiting[size++] = i;
        }
        return wait;                                // days never answered keep their 0
    }
}
