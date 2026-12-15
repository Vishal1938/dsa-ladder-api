import java.util.*;

class Solution {
    public int maxCourses(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, (p, q) -> Integer.compare(p[1], q[1]));
        return best(byDeadline, 0, 0);                           // try taking and skipping every course
    }

    private int best(int[][] byDeadline, int at, long day) {
        if (at == byDeadline.length) return 0;
        int skip = best(byDeadline, at + 1, day);
        if (day + byDeadline[at][0] > byDeadline[at][1]) return skip;
        return Math.max(skip, 1 + best(byDeadline, at + 1, day + byDeadline[at][0]));
    }
}
