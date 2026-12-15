import java.util.*;

class Solution {
    public int maxCourses(int[][] courses) {
        int[][] byDeadline = courses.clone();
        Arrays.sort(byDeadline, (p, q) -> Integer.compare(p[1], q[1]));
        PriorityQueue<Integer> taken = new PriorityQueue<>(Comparator.reverseOrder());
        long day = 0;
        for (int[] course : byDeadline) {
            taken.add(course[0]);
            day += course[0];
            if (day > course[1]) day -= taken.poll();            // swap the longest one out; the count is unchanged
        }
        return taken.size();
    }
}
